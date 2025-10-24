from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta
from .models import Asset, AssetModel
from employees.models import Employee
from audit.utils import store_original_values, create_audit_trail

# Define which fields we care about for audit trail
AUDITABLE_FIELDS = [
    'status', 'assigned_to', 'business_unit', 'asset_model', 'manufacturer',
    'device_quality', 'cost', 'purchase_date', 'warranty_end_date', 'location',
    'notes', 'serial_number', 'asset_tag', 'name'
]

# Field display names for better audit descriptions
FIELD_DISPLAY_NAMES = {
    'status': 'Status',
    'assigned_to': 'Assigned To',
    'business_unit': 'Business Unit',
    'asset_model': 'Asset Model',
    'manufacturer': 'Manufacturer',
    'device_quality': 'Device Quality',
    'cost': 'Cost',
    'purchase_date': 'Purchase Date',
    'warranty_end_date': 'Warranty End Date',
    'location': 'Location',
    'notes': 'Notes',
    'serial_number': 'Serial Number',
    'asset_tag': 'Asset Tag',
    'name': 'Name'
}


@receiver(pre_save, sender=Asset)
def asset_pre_save(sender, instance, **kwargs):
    print(f"=== ASSET PRE_SAVE SIGNAL ===")
    print(f"Asset ID: {instance.pk}")
    print(f"Is adding: {instance._state.adding}")
    print(f"Instance data: {instance.__dict__}")
    
    # Store original values for audit trail
    store_original_values(instance, AUDITABLE_FIELDS)
    """
    Handle asset pre-save logic:
    - Set manufacturer from asset_model
    - Set device_quality to default
    - If employee assigned, change business unit to employee business unit
    - If no purchase cost, use model default pricing
    - If no purchase_date, set to today
    - If no warranty_expiry, calculate from today + model default warranty duration
    - If no asset_tag, use serial_number
    """
    # Always process coupling logic for both new and existing assets
    # For new assets: set defaults
    # For existing assets: maintain coupling relationships
    
    # Set manufacturer from asset_model (always maintain coupling)
    if instance.asset_model:
        try:
            from manufacturers.models import Manufacturer
            # Get manufacturer from the model
            manufacturer = Manufacturer.objects.get(id=instance.asset_model.manufacturer_id)
            instance.manufacturer = manufacturer
            print(f"Asset: Set manufacturer from model: {manufacturer}")
        except Exception as e:
            print(f"Asset: Could not set manufacturer: {e}")
    
    # Set default device_quality if not set
    if not instance.device_quality:
        try:
            from manufacturers.models import DeviceQuality
            default_quality = DeviceQuality.objects.filter(is_active=True).first()
            if default_quality:
                instance.device_quality = default_quality
                print(f"Asset: Set device_quality to default: {default_quality.label}")
        except Exception as e:
            print(f"Asset: Could not set device_quality: {e}")
    
    # If employee assigned, change business unit to employee business unit (always maintain coupling)
    if instance.assigned_to:
        try:
            employee = Employee.objects.get(id=instance.assigned_to.id)
            if employee.business_unit:
                instance.business_unit = employee.business_unit
                print(f"Asset: Set business_unit to employee's business unit: {employee.business_unit}")
        except Employee.DoesNotExist:
            print(f"Asset: Employee {instance.assigned_to} not found")
    
    # Only set defaults for new assets
    if not instance.pk or instance._state.adding:
        # If no cost, use model default pricing
        if not instance.cost or instance.cost == 0:
            if instance.asset_model_id:
                try:
                    asset_model = AssetModel.objects.get(id=instance.asset_model_id)
                    if asset_model.pricing:
                        # Try to get default cost from pricing JSON field
                        default_cost = asset_model.pricing.get('default_cost')
                        if default_cost:
                            instance.cost = default_cost
                            print(f"Asset: Set cost to model default: {default_cost}")
                except AssetModel.DoesNotExist:
                    print(f"Asset: AssetModel {instance.asset_model_id} not found")
        
        # If no purchase_date, set to today
        if not instance.purchase_date:
            from datetime import datetime
            instance.purchase_date = datetime.now()
            print(f"Asset: Set purchase_date to today: {instance.purchase_date}")
        
        # If no warranty_end_date, calculate from today + model default warranty duration
        if not instance.warranty_end_date:
            if instance.asset_model_id:
                try:
                    asset_model = AssetModel.objects.get(id=instance.asset_model_id)
                    if asset_model.warranty_duration_months:
                        warranty_months = asset_model.warranty_duration_months
                        from datetime import datetime
                        instance.warranty_end_date = datetime.now() + timedelta(days=warranty_months * 30)
                        print(f"Asset: Set warranty_end_date to {warranty_months} months from today: {instance.warranty_end_date}")
                except AssetModel.DoesNotExist:
                    print(f"Asset: AssetModel {instance.asset_model_id} not found")
        
        # If no asset_tag, use serial_number
        if not instance.asset_tag and instance.serial_number:
            instance.asset_tag = instance.serial_number
            print(f"Asset: Set asset_tag to serial_number: {instance.asset_tag}")


@receiver(post_save, sender=Asset)
def asset_post_save(sender, instance, created, **kwargs):
    """Create audit trail entries for asset changes"""
    create_audit_trail(instance, created, AUDITABLE_FIELDS, FIELD_DISPLAY_NAMES)
    
    if created:
        print(f"Asset: New asset created with ID {instance.id}")
        # Here you could add logic for:
        # - Sending notifications
        # - Creating audit logs
        # - Updating related models
    else:
        print(f"Asset: Asset {instance.id} updated")
