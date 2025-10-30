from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from qa.models import QAResult, QAInstance, QATemplate, QAChecklistItem
from assets.models import Asset, AssetType


@receiver(post_save, sender=QAResult)
def evaluate_qa_instance_completion(sender, instance: QAResult, **kwargs):
    """
    When a QAResult is saved, check if the current QAInstance has
    results for ALL checklist items associated with the asset's type.

    - If any have failed: set Asset.status -> "in_staging" and QAInstance.qa_status -> "failed".
    - If all have passed: set Asset.status -> "awaiting_shipping" and QAInstance.qa_status -> "passed".
    - Otherwise (pending/skipped/incomplete): do nothing.
    """
    qa_instance: QAInstance = instance.qa_instance
    asset: Asset = qa_instance.asset

    # Resolve AssetType robustly: prefer asset.asset_model.asset_type, fallback to asset.asset_type (FK),
    # or map string value to AssetType if necessary.
    asset_type_obj = None
    try:
        # If Asset has an asset_model with a FK to AssetType
        model = getattr(asset, "asset_model", None)
        if model and getattr(model, "asset_type_id", None):
            asset_type_obj = model.asset_type
    except Exception:
        pass

    if asset_type_obj is None:
        # If Asset has a direct FK to AssetType
        direct_fk = getattr(asset, "asset_type", None)
        if isinstance(direct_fk, AssetType):
            asset_type_obj = direct_fk
        elif direct_fk:
            # If it's an ID-like, try to fetch
            try:
                asset_type_obj = AssetType.objects.filter(pk=direct_fk).first()
            except Exception:
                asset_type_obj = None

    if asset_type_obj is None:
        # If the asset stores a string value, map by value field
        value = getattr(asset, "asset_type", None)
        if isinstance(value, str):
            asset_type_obj = AssetType.objects.filter(value=value).first()

    if asset_type_obj is None:
        # Cannot determine required checklist without an asset type
        return

    # All active templates for this asset type
    template_ids = (
        QATemplate.objects.filter(asset_types=asset_type_obj, is_active=True)
        .values_list("id", flat=True)
    )
    if not template_ids:
        return

    # All active checklist items across those templates
    required_item_ids = list(
        QAChecklistItem.objects.filter(qa_template_id__in=template_ids, is_active=True)
        .values_list("id", flat=True)
    )
    if not required_item_ids:
        return

    # All results recorded for this instance that correspond to required items
    from qa.models import QAResult as QAResultModel  # avoid potential circulars

    results_qs = QAResultModel.objects.filter(
        qa_instance=qa_instance, checklist_item_id__in=required_item_ids
    )
    # Not all results provided yet
    if results_qs.count() < len(required_item_ids):
        return

    statuses = list(results_qs.values_list("status", flat=True))

    # Do not change anything until ALL required tasks have been performed
    # Per requirements: a task is considered performed if it has a value of
    # passed, failed, or N/A (skipped). Only 'pending' indicates not performed yet.
    if any(s == "pending" for s in statuses):
        return

    # If any failed -> fail, otherwise no failures (passed or N/A only) -> pass
    if any(status == "failed" for status in statuses):
        new_asset_status = "in_staging"
        new_qa_status = "failed"
    else:
        new_asset_status = "awaiting_shipping"
        new_qa_status = "passed"


    def _apply_updates():
        Asset.objects.filter(pk=asset.pk).update(status=new_asset_status)
        QAInstance.objects.filter(pk=qa_instance.pk).update(qa_status=new_qa_status)

    # Apply updates after the current transaction commits to avoid race conditions
    transaction.on_commit(_apply_updates)
    print('passed')


