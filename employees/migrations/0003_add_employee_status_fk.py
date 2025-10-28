# Generated manually to fix employee status data

from django.db import migrations, models
import django.db.models.deletion


def cleanup_employee_statuses(apps, schema_editor):
    """Clean up EmployeeStatus records to only have Active, Inactive, Retired"""
    EmployeeStatus = apps.get_model('employees', 'EmployeeStatus')
    
    # Delete all existing statuses
    EmployeeStatus.objects.all().delete()
    
    # Create the three correct statuses
    EmployeeStatus.objects.create(
        id='status-active',
        value='Active',
        label='Active',
        description='Currently active employee',
        is_active=True,
        display_order=0
    )
    
    EmployeeStatus.objects.create(
        id='status-inactive',
        value='Inactive',
        label='Inactive',
        description='Inactive employee',
        is_active=True,
        display_order=1
    )
    
    EmployeeStatus.objects.create(
        id='status-retired',
        value='Retired',
        label='Retired',
        description='Retired employee',
        is_active=True,
        display_order=2
    )


def migrate_employee_status_data(apps, schema_editor):
    """Map existing employee status strings to EmployeeStatus foreign keys"""
    Employee = apps.get_model('employees', 'Employee')
    EmployeeStatus = apps.get_model('employees', 'EmployeeStatus')
    
    # Get the status mappings
    status_mapping = {
        'Active': EmployeeStatus.objects.get(value='Active'),
        'Contractor': EmployeeStatus.objects.get(value='Active'),  # Map contractors to Active
        'Inactive': EmployeeStatus.objects.get(value='Inactive'),
        'On Leave': EmployeeStatus.objects.get(value='Inactive'),  # Map on leave to Inactive
        'Terminated': EmployeeStatus.objects.get(value='Retired'),  # Map terminated to Retired
    }
    
    # Update all employees
    for employee in Employee.objects.all():
        if employee.status in status_mapping:
            employee.employee_status = status_mapping[employee.status]
            employee.save()


def reverse_migrate_employee_status_data(apps, schema_editor):
    """Reverse the migration by copying employee_status back to status field"""
    Employee = apps.get_model('employees', 'Employee')
    
    for employee in Employee.objects.all():
        if employee.employee_status:
            employee.status = employee.employee_status.value.lower()
            employee.save()


class Migration(migrations.Migration):

    dependencies = [
        ('employees', '0002_historicalemployee_historicalemployeestatus'),
    ]

    operations = [
        # Add the new foreign key field
        migrations.AddField(
            model_name='employee',
            name='employee_status',
            field=models.ForeignKey(
                blank=True, 
                null=True, 
                on_delete=django.db.models.deletion.PROTECT, 
                related_name='employees', 
                to='employees.employeestatus'
            ),
        ),
        
        # Clean up EmployeeStatus records
        migrations.RunPython(cleanup_employee_statuses, migrations.RunPython.noop),
        
        # Migrate the data
        migrations.RunPython(migrate_employee_status_data, reverse_migrate_employee_status_data),
        
        # Make the field required (remove null=True, blank=True)
        migrations.AlterField(
            model_name='employee',
            name='employee_status',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT, 
                related_name='employees', 
                to='employees.employeestatus'
            ),
        ),
        
        # Remove the old status field
        migrations.RemoveField(
            model_name='employee',
            name='status',
        ),
    ]
