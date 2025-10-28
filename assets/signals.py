from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta
from .models import Asset, AssetModel
from employees.models import Employee
from audit.models import AuditTrail, Alert
import uuid

@receiver(pre_save, sender=Asset)
def asset_pre_save(sender, instance, **kwargs):
    print(f"=== ASSET PRE_SAVE SIGNAL ===")
    print(f"Asset ID: {instance.pk}")
    print(f"Is adding: {instance._state.adding}")
    print(f"Instance data: {instance.__dict__}")
    
    # Store old values for audit trail
    if not instance._state.adding and instance.pk:
        try:
            old_instance = Asset.objects.get(pk=instance.pk)
            instance._old_values = {
                'asset_tag': old_instance.asset_tag,
                'name': old_instance.name,
                'status': old_instance.status,
                'serial_number': old_instance.serial_number,
                'assigned_to': old_instance.assigned_to_id if old_instance.assigned_to else None,
                'business_unit': old_instance.business_unit_id if old_instance.business_unit else None,
                'manufacturer': old_instance.manufacturer_id if old_instance.manufacturer else None,
                'asset_model': old_instance.asset_model_id if old_instance.asset_model else None,
                'cost': str(old_instance.cost) if old_instance.cost else None,
                'purchase_date': old_instance.purchase_date.isoformat() if old_instance.purchase_date else None,
                'warranty_end_date': old_instance.warranty_end_date.isoformat() if old_instance.warranty_end_date else None,
                'location': old_instance.location,
                'notes': old_instance.notes,
            }
            print(f"Asset: Stored old values for audit: {instance._old_values}")
        except Asset.DoesNotExist:
            print(f"Asset: Could not find old instance for audit")
            instance._old_values = {}
    else:
        instance._old_values = {}
    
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
    print(f"=== ASSET POST_SAVE SIGNAL ===")
    print(f"Asset ID: {instance.id}")
    print(f"Created: {created}")
    
    # Get current user (if available)
    current_user = None
    try:
        from django.contrib.auth.models import AnonymousUser
        current_user = AnonymousUser()
    except:
        current_user = None
    
    # Ensure we have a valid user_id
    user_id = 'system'
    user_name = 'System'
    if current_user and hasattr(current_user, 'id') and current_user.id:
        user_id = str(current_user.id)
        user_name = getattr(current_user, 'username', 'System')
    
    print(f"Asset: Using user_id='{user_id}', user_name='{user_name}'")
    
    if created:
        # New asset created
        print(f"Asset: New asset created with ID {instance.id}")
        
        # Create audit trail for creation
        try:
            audit_id = f"audit-{uuid.uuid4().hex[:12]}"
            AuditTrail.objects.create(
                id=audit_id,
                entity_type='asset',
                entity_id=instance.id,
                action='created',
                user_id=user_id,
                user_name=user_name,
                details=f'Asset {instance.asset_tag} ({instance.name}) was created',
                new_values={
                    'asset_tag': instance.asset_tag,
                    'name': instance.name,
                    'status': instance.status,
                    'serial_number': instance.serial_number,
                    'assigned_to': instance.assigned_to_id if instance.assigned_to else None,
                    'business_unit': instance.business_unit_id if instance.business_unit else None,
                    'manufacturer': instance.manufacturer_id if instance.manufacturer else None,
                    'asset_model': instance.asset_model_id if instance.asset_model else None,
                    'cost': str(instance.cost) if instance.cost else None,
                    'purchase_date': instance.purchase_date.isoformat() if instance.purchase_date else None,
                    'warranty_end_date': instance.warranty_end_date.isoformat() if instance.warranty_end_date else None,
                    'location': instance.location,
                    'notes': instance.notes,
                },
                old_values={}
            )
            print(f"Asset: Created audit trail for asset creation: {audit_id}")
        except Exception as e:
            print(f"Asset: Error creating audit trail for creation: {e}")
        
        # Create alert for new asset
        try:
            alert_id = f"alert-{uuid.uuid4().hex[:12]}"
            Alert.objects.create(
                id=alert_id,
                title=f"New Asset Added: {instance.asset_tag}",
                message=f"Asset {instance.asset_tag} ({instance.name}) has been added to the system",
                severity='low',
                status='active',
                entity_type='asset',
                entity_id=instance.id,
                created_by=user_id
            )
            print(f"Asset: Created alert for new asset: {alert_id}")
        except Exception as e:
            print(f"Asset: Error creating alert for new asset: {e}")
    
    else:
        # Asset updated
        print(f"Asset: Asset {instance.id} updated")
        
        # Create audit trail for updates
        if hasattr(instance, '_old_values') and instance._old_values:
            try:
                # Prepare new values
                new_values = {
                    'asset_tag': instance.asset_tag,
                    'name': instance.name,
                    'status': instance.status,
                    'serial_number': instance.serial_number,
                    'assigned_to': instance.assigned_to_id if instance.assigned_to else None,
                    'business_unit': instance.business_unit_id if instance.business_unit else None,
                    'manufacturer': instance.manufacturer_id if instance.manufacturer else None,
                    'asset_model': instance.asset_model_id if instance.asset_model else None,
                    'cost': str(instance.cost) if instance.cost else None,
                    'purchase_date': instance.purchase_date.isoformat() if instance.purchase_date else None,
                    'warranty_end_date': instance.warranty_end_date.isoformat() if instance.warranty_end_date else None,
                    'location': instance.location,
                    'notes': instance.notes,
                }
                
                # Find changed fields
                changed_fields = []
                for key, new_value in new_values.items():
                    old_value = instance._old_values.get(key)
                    if old_value != new_value:
                        changed_fields.append(f"{key}: {old_value} → {new_value}")
                
                if changed_fields:
                    audit_id = f"audit-{uuid.uuid4().hex[:12]}"
                    AuditTrail.objects.create(
                        id=audit_id,
                        entity_type='asset',
                        entity_id=instance.id,
                        action='updated',
                        user_id=user_id,
                        user_name=user_name,
                        details=f'Asset {instance.asset_tag} ({instance.name}) was updated. Changes: {", ".join(changed_fields)}',
                        new_values=new_values,
                        old_values=instance._old_values
                    )
                    print(f"Asset: Created audit trail for asset update: {audit_id}")
                    print(f"Asset: Changed fields: {changed_fields}")
                else:
                    print(f"Asset: No changes detected, skipping audit trail")
                    
            except Exception as e:
                print(f"Asset: Error creating audit trail for update: {e}")
        
        # Check for important changes that might need alerts
        try:
            if hasattr(instance, '_old_values') and instance._old_values:
                # Check if status changed
                old_status = instance._old_values.get('status')
                new_status = instance.status
                
                if old_status != new_status:
                    alert_id = f"alert-{uuid.uuid4().hex[:12]}"
                    Alert.objects.create(
                        id=alert_id,
                        title=f"Asset Status Changed: {instance.asset_tag}",
                        message=f"Asset {instance.asset_tag} ({instance.name}) status changed to {new_status}",
                        severity='medium',
                        status='active',
                        entity_type='asset',
                        entity_id=instance.id,
                        created_by=user_id
                    )
                    print(f"Asset: Created alert for status change: {alert_id}")
                
                # Check if assigned_to changed
                old_assigned = instance._old_values.get('assigned_to')
                new_assigned = instance.assigned_to_id if instance.assigned_to else None
                
                if old_assigned != new_assigned:
                    assigned_name = "Unassigned"
                    if instance.assigned_to:
                        assigned_name = f"{instance.assigned_to.first_name} {instance.assigned_to.last_name}"
                    
                    alert_id = f"alert-{uuid.uuid4().hex[:12]}"
                    Alert.objects.create(
                        id=alert_id,
                        title=f"Asset Assignment Changed: {instance.asset_tag}",
                        message=f"Asset {instance.asset_tag} ({instance.name}) assigned to {assigned_name}",
                        severity='low',
                        status='active',
                        entity_type='asset',
                        entity_id=instance.id,
                        created_by=user_id
                    )
                    print(f"Asset: Created alert for assignment change: {alert_id}")
                    
        except Exception as e:
            print(f"Asset: Error creating alerts for changes: {e}")
    
    # Clean up old values
    if hasattr(instance, '_old_values'):
        delattr(instance, '_old_values')
