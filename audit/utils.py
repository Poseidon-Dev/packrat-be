from django.utils import timezone
from audit.models import AuditTrail
import uuid

# Store original values for comparison
_original_values = {}

def store_original_values(instance, auditable_fields):
    """Store original values before save to compare changes"""
    if instance.pk:
        try:
            original = instance.__class__.objects.get(pk=instance.pk)
            _original_values[instance.pk] = {}
            for field in auditable_fields:
                if hasattr(original, field):
                    _original_values[instance.pk][field] = getattr(original, field)
        except instance.__class__.DoesNotExist:
            pass

def create_audit_trail(instance, created, auditable_fields, field_display_names):
    """Create audit trail entries for field changes"""
    changes = {}
    old_values = {}
    new_values = {}
    
    if created:
        # For new objects, all fields are "new"
        action = 'CREATE'
        for field in auditable_fields:
            if hasattr(instance, field):
                value = getattr(instance, field)
                if value is not None:
                    new_values[field] = str(value)
                    changes[field] = f"Set to {value}"
    else:
        # For updates, compare with original values
        action = 'UPDATE'
        original_values = _original_values.get(instance.pk, {})
        
        for field in auditable_fields:
            if hasattr(instance, field):
                current_value = getattr(instance, field)
                original_value = original_values.get(field)
                
                # Check if value actually changed
                if current_value != original_value:
                    old_values[field] = str(original_value) if original_value is not None else None
                    new_values[field] = str(current_value) if current_value is not None else None
                    changes[field] = f"Changed from {original_value} to {current_value}"
    
    # Only create audit entry if there are changes
    if changes:
        # Generate unique ID
        audit_id = f"audit-{uuid.uuid4().hex[:12]}"
        
        # Create details string with display names
        details_parts = []
        
        for field, change_desc in changes.items():
            display_name = field_display_names.get(field, field.replace('_', ' ').title())
            details_parts.append(f"{display_name}: {change_desc}")
        details = "; ".join(details_parts)
        
        # Get user info (you might want to get this from request context)
        user_id = ""
        user_name = ""
        # TODO: Get actual user from request context or session
        
        # Create audit trail entry
        try:
            AuditTrail.objects.create(
                id=audit_id,
                entity_type=instance.__class__.__name__.lower(),
                entity_id=str(instance.pk),
                action=action,
                details=details,
                old_values=old_values,
                new_values=new_values,
                user_id=user_id,
                user_name=user_name,
                timestamp=timezone.now()
            )
            
            print(f"Audit: Created {action} audit for {instance.__class__.__name__} {instance.pk}")
            print(f"Audit: Changes: {details}")
        except Exception as e:
            print(f"Audit: Error creating audit trail: {e}")
    
    # Clean up stored original values
    if instance.pk in _original_values:
        del _original_values[instance.pk]
