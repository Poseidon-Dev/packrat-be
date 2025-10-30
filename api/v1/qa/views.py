from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from assets.models import AssetType, Asset
from django_filters.rest_framework import DjangoFilterBackend
from qa.models import QATemplate, QAChecklistItem, QAInstance, QAResult
from .serializers import QATemplateSerializer, QAChecklistItemSerializer, QAInstanceSerializer, QAResultSerializer

class QATemplateViewSet(viewsets.ModelViewSet):
    queryset = QATemplate.objects.all()
    serializer_class = QATemplateSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'asset_types']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_date']
    ordering = ['name']

class QAChecklistItemViewSet(viewsets.ModelViewSet):
    queryset = QAChecklistItem.objects.all()
    serializer_class = QAChecklistItemSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'qa_template', 'is_required']
    search_fields = ['item_name', 'description']
    ordering_fields = ['display_order', 'item_name']
    ordering = ['display_order', 'item_name']

class QAInstanceViewSet(viewsets.ModelViewSet):
    queryset = QAInstance.objects.all()
    serializer_class = QAInstanceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['qa_status', 'asset', 'qa_template', 'qa_tested_by']
    search_fields = ['qa_notes']
    ordering_fields = ['qa_date', 'created_date']
    ordering = ['-qa_date']

    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """
        Mark a QA instance as complete. Evaluates all required checklist items for the
        asset's type across all active templates:
        - If any failed: asset -> in_staging, instance -> failed
        - Else (no failures): asset -> awaiting_shipping, instance -> passed
        Only proceeds if all required items have a non-pending value (passed/failed/skipped).
        """
        instance: QAInstance = self.get_object()

        # Resolve AssetType for this asset
        asset: Asset = instance.asset
        asset_type_obj = None
        model = getattr(asset, 'asset_model', None)
        if model and getattr(model, 'asset_type_id', None):
            asset_type_obj = model.asset_type
        if asset_type_obj is None:
            direct_fk = getattr(asset, 'asset_type', None)
            if isinstance(direct_fk, AssetType):
                asset_type_obj = direct_fk
            elif direct_fk:
                try:
                    asset_type_obj = AssetType.objects.filter(pk=direct_fk).first()
                except Exception:
                    asset_type_obj = None
        if asset_type_obj is None and isinstance(getattr(asset, 'asset_type', None), str):
            asset_type_obj = AssetType.objects.filter(value=asset.asset_type).first()

        if asset_type_obj is None:
            return Response({'detail': 'Unable to resolve asset type for QA completion.'}, status=status.HTTP_400_BAD_REQUEST)

        # Gather required checklist items across active templates for this type
        from qa.models import QATemplate, QAChecklistItem, QAResult as QAResultModel
        template_ids = QATemplate.objects.filter(asset_types=asset_type_obj, is_active=True).values_list('id', flat=True)
        item_ids = list(QAChecklistItem.objects.filter(qa_template_id__in=template_ids, is_active=True).values_list('id', flat=True))

        results_qs = QAResultModel.objects.filter(qa_instance=instance, checklist_item_id__in=item_ids)
        if results_qs.count() < len(item_ids):
            return Response({'detail': 'Not all checklist items have results yet.'}, status=status.HTTP_400_BAD_REQUEST)

        statuses = list(results_qs.values_list('status', flat=True))
        if any(s == 'pending' for s in statuses):
            return Response({'detail': 'Some checklist items are still pending.'}, status=status.HTTP_400_BAD_REQUEST)

        if any(s == 'failed' for s in statuses):
            new_asset_status = 'in_staging'
            new_qa_status = 'failed'
        else:
            new_asset_status = 'awaiting_shipping'
            new_qa_status = 'passed'

        def _apply():
            Asset.objects.filter(pk=asset.pk).update(status=new_asset_status)
            from qa.models import QAInstance as QAInstanceModel
            QAInstanceModel.objects.filter(pk=instance.pk).update(qa_status=new_qa_status)

        transaction.on_commit(_apply)
        serializer = self.get_serializer(instance)
        return Response({
            'instance': serializer.data,
            'asset_status': new_asset_status,
            'qa_status': new_qa_status,
            'asset_id': asset.id,
        })

class QAResultViewSet(viewsets.ModelViewSet):
    queryset = QAResult.objects.all()
    serializer_class = QAResultSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'qa_instance', 'checklist_item', 'tested_by']
    search_fields = ['notes']
    ordering_fields = ['test_date', 'created_date']
    ordering = ['test_date']
