from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.utils import timezone
from django.contrib.auth import get_user_model
from .models import Employee
from audit.models import AuditTrail, Alert
import uuid

User = get_user_model()

@receiver(pre_save, sender=Employee)
def employee_pre_save(sender, instance, **kwargs):
    print(f"=== EMPLOYEE PRE_SAVE SIGNAL ===")
    print(f"Employee ID: {instance.pk}")
    print(f"Is adding: {instance._state.adding}")
    print(f"Instance data: {instance.__dict__}")
    
    # Store old values for audit trail
    if not instance._state.adding and instance.pk:
        try:
            old_instance = Employee.objects.get(pk=instance.pk)
            instance._old_values = {
                'employee_id': old_instance.employee_id,
                'first_name': old_instance.first_name,
                'last_name': old_instance.last_name,
                'email': old_instance.email,
                'employee_status': old_instance.employee_status_id if old_instance.employee_status else None,
                'business_unit': old_instance.business_unit_id if old_instance.business_unit else None,
                'department': old_instance.department,
                'position': old_instance.position,
                'manager': old_instance.manager_id if old_instance.manager else None,
                'phone': old_instance.phone,
                'mobile': old_instance.mobile,
                'hire_date': old_instance.hire_date.isoformat() if old_instance.hire_date else None,
                'termination_date': old_instance.termination_date.isoformat() if old_instance.termination_date else None,
            }
            print(f"Employee: Stored old values for audit: {instance._old_values}")
        except Employee.DoesNotExist:
            print(f"Employee: Could not find old instance for audit")
            instance._old_values = {}
    else:
        instance._old_values = {}

@receiver(post_save, sender=Employee)
def employee_post_save(sender, instance, created, **kwargs):
    print(f"=== EMPLOYEE POST_SAVE SIGNAL ===")
    print(f"Employee ID: {instance.id}")
    print(f"Created: {created}")
    
    # Get current user (if available)
    current_user = None
    try:
        # Try to get current user from thread local or request
        from django.contrib.auth.models import AnonymousUser
        # This is a simplified approach - in production you'd want to get the actual user
        current_user = AnonymousUser()
    except:
        current_user = None
    
    # Ensure we have a valid user_id
    user_id = 'system'
    user_name = 'System'
    if current_user and hasattr(current_user, 'id') and current_user.id:
        user_id = str(current_user.id)
        user_name = getattr(current_user, 'username', 'System')
    
    print(f"Employee: Using user_id='{user_id}', user_name='{user_name}'")
    
    if created:
        # New employee created
        print(f"Employee: New employee created with ID {instance.id}")
        
        # Create audit trail for creation
        try:
            audit_id = f"audit-{uuid.uuid4().hex[:12]}"
            AuditTrail.objects.create(
                id=audit_id,
                entity_type='employee',
                entity_id=instance.id,
                action='created',
                user_id=user_id,
                user_name=user_name,
                details=f'Employee {instance.first_name} {instance.last_name} ({instance.employee_id}) was created',
                new_values={
                    'employee_id': instance.employee_id,
                    'first_name': instance.first_name,
                    'last_name': instance.last_name,
                    'email': instance.email,
                    'employee_status': instance.employee_status_id if instance.employee_status else None,
                    'business_unit': instance.business_unit_id if instance.business_unit else None,
                    'department': instance.department,
                    'position': instance.position,
                    'manager': instance.manager_id if instance.manager else None,
                    'phone': instance.phone,
                    'mobile': instance.mobile,
                    'hire_date': instance.hire_date.isoformat() if instance.hire_date else None,
                    'termination_date': instance.termination_date.isoformat() if instance.termination_date else None,
                },
                old_values={}
            )
            print(f"Employee: Created audit trail for employee creation: {audit_id}")
        except Exception as e:
            print(f"Employee: Error creating audit trail for creation: {e}")
        
        # Create alert for new employee
        try:
            alert_id = f"alert-{uuid.uuid4().hex[:12]}"
            Alert.objects.create(
                id=alert_id,
                title=f"New Employee Added: {instance.first_name} {instance.last_name}",
                message=f"Employee {instance.first_name} {instance.last_name} ({instance.employee_id}) has been added to the system",
                severity='low',
                status='active',
                entity_type='employee',
                entity_id=instance.id,
                created_by=user_id
            )
            print(f"Employee: Created alert for new employee: {alert_id}")
        except Exception as e:
            print(f"Employee: Error creating alert for new employee: {e}")
    
    else:
        # Employee updated
        print(f"Employee: Employee {instance.id} updated")
        
        # Create audit trail for updates
        if hasattr(instance, '_old_values') and instance._old_values:
            try:
                # Prepare new values
                new_values = {
                    'employee_id': instance.employee_id,
                    'first_name': instance.first_name,
                    'last_name': instance.last_name,
                    'email': instance.email,
                    'employee_status': instance.employee_status_id if instance.employee_status else None,
                    'business_unit': instance.business_unit_id if instance.business_unit else None,
                    'department': instance.department,
                    'position': instance.position,
                    'manager': instance.manager_id if instance.manager else None,
                    'phone': instance.phone,
                    'mobile': instance.mobile,
                    'hire_date': instance.hire_date.isoformat() if instance.hire_date else None,
                    'termination_date': instance.termination_date.isoformat() if instance.termination_date else None,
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
                        entity_type='employee',
                        entity_id=instance.id,
                        action='updated',
                        user_id=user_id,
                        user_name=user_name,
                        details=f'Employee {instance.first_name} {instance.last_name} ({instance.employee_id}) was updated. Changes: {", ".join(changed_fields)}',
                        new_values=new_values,
                        old_values=instance._old_values
                    )
                    print(f"Employee: Created audit trail for employee update: {audit_id}")
                    print(f"Employee: Changed fields: {changed_fields}")
                else:
                    print(f"Employee: No changes detected, skipping audit trail")
                    
            except Exception as e:
                print(f"Employee: Error creating audit trail for update: {e}")
        
        # Check for important changes that might need alerts
        try:
            if hasattr(instance, '_old_values') and instance._old_values:
                # Check if employee status changed
                old_status = instance._old_values.get('employee_status')
                new_status = instance.employee_status_id if instance.employee_status else None
                
                if old_status != new_status:
                    status_label = instance.employee_status.label if instance.employee_status else 'Unknown'
                    alert_id = f"alert-{uuid.uuid4().hex[:12]}"
                    Alert.objects.create(
                        id=alert_id,
                        title=f"Employee Status Changed: {instance.first_name} {instance.last_name}",
                        message=f"Employee {instance.first_name} {instance.last_name} ({instance.employee_id}) status changed to {status_label}",
                        severity='medium',
                        status='active',
                        entity_type='employee',
                        entity_id=instance.id,
                        created_by=user_id
                    )
                    print(f"Employee: Created alert for status change: {alert_id}")
                
                # Check if business unit changed
                old_bu = instance._old_values.get('business_unit')
                new_bu = instance.business_unit_id if instance.business_unit else None
                
                if old_bu != new_bu:
                    bu_name = instance.business_unit.name if instance.business_unit else 'None'
                    alert_id = f"alert-{uuid.uuid4().hex[:12]}"
                    Alert.objects.create(
                        id=alert_id,
                        title=f"Employee Business Unit Changed: {instance.first_name} {instance.last_name}",
                        message=f"Employee {instance.first_name} {instance.last_name} ({instance.employee_id}) moved to business unit {bu_name}",
                        severity='low',
                        status='active',
                        entity_type='employee',
                        entity_id=instance.id,
                        created_by=user_id
                    )
                    print(f"Employee: Created alert for business unit change: {alert_id}")
                    
        except Exception as e:
            print(f"Employee: Error creating alerts for changes: {e}")
    
    # Clean up old values
    if hasattr(instance, '_old_values'):
        delattr(instance, '_old_values')
