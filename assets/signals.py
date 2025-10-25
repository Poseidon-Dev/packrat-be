from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta
from .models import Asset, AssetModel
from employees.models import Employee

@receiver(pre_save, sender=Asset)
def asset_pre_save(sender, instance, **kwargs):
    print(f"=== ASSET PRE_SAVE SIGNAL ===")
    print(f"Asset ID: {instance.pk}")
    print(f"Is adding: {instance._state.adding}")
    print(f"Instance data: {instance.__dict__}")
    
    # Always process coupling logic for both new and existing assets
    # Set manufacturer from asset_model (always maintain coupling)
    if instance.asset_model:
        try:
            from manufacturers.models import Manufacturer
            manufacturer = Manufacturer.objects.get(id=instance.asset_model.manufacturer_id)
            instance.manufacturer = manufacturer
            print(f"Asset: Set manufacturer from model: {manufacturer}")
        except Exception as e:
            print(f"Asset: Could not set manufacturer: {e}")
    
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
        
        # If no cost, use model default pricing
        if not instance.cost or instance.cost == 0:
            if instance.asset_model:
                try:
                    if instance.asset_model.pricing:
                        default_cost = instance.asset_model.pricing.get('default_cost')
                        if default_cost:
                            instance.cost = default_cost
                            print(f"Asset: Set cost to model default: {default_cost}")
                except Exception as e:
                    print(f"Asset: Could not set cost from model pricing: {e}")
        
        # If no purchase_date, set to today
        if not instance.purchase_date:
            instance.purchase_date = timezone.now()
            print(f"Asset: Set purchase_date to today: {instance.purchase_date}")
        
        # If no warranty_end_date, calculate from today + model default warranty duration
        if not instance.warranty_end_date:
            if instance.asset_model:
                try:
                    if instance.asset_model.warranty_duration_months:
                        warranty_months = instance.asset_model.warranty_duration_months
                        instance.warranty_end_date = timezone.now() + timedelta(days=warranty_months * 30)
                        print(f"Asset: Set warranty_end_date to {warranty_months} months from today: {instance.warranty_end_date}")
                except Exception as e:
                    print(f"Asset: Could not set warranty_end_date: {e}")
        
        # If no asset_tag, use serial_number
        if not instance.asset_tag and instance.serial_number:
            instance.asset_tag = instance.serial_number
            print(f"Asset: Set asset_tag to serial_number: {instance.asset_tag}")


@receiver(post_save, sender=Asset)
def asset_post_save(sender, instance, created, **kwargs):
    if created:
        print(f"Asset: New asset created with ID {instance.id}")
    else:
        print(f"Asset: Asset {instance.id} updated")
