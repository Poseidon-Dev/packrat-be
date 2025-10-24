#!/usr/bin/env python
"""
Seed the database with sample data for testing
"""
import os
import sys
import django
from django.utils import timezone
from datetime import datetime, timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'packrat.settings')
django.setup()

from employees.models import Employee, EmployeeStatus
from business_units.models import BusinessUnit
from manufacturers.models import Manufacturer, DeviceQuality
from assets.models import AssetType, AssetStatus, AssetModel, Asset
from security.models import Role, UserRole, UserSettings

def create_sample_data():
    print("Creating sample data...")
    
    # Create Employee Statuses
    active_status, _ = EmployeeStatus.objects.get_or_create(
        id='status-active',
        defaults={
            'value': 'active',
            'label': 'Active',
            'description': 'Currently employed',
            'display_order': 1
        }
    )
    
    inactive_status, _ = EmployeeStatus.objects.get_or_create(
        id='status-inactive',
        defaults={
            'value': 'inactive',
            'label': 'Inactive',
            'description': 'Not currently active',
            'display_order': 2
        }
    )
    
    # Create Business Units
    engineering_bu, _ = BusinessUnit.objects.get_or_create(
        id='bu-engineering',
        defaults={
            'name': 'Engineering',
            'code': 'ENG',
            'description': 'Software Engineering and Development',
            'level': 1,
            'path': '/Engineering',
            'phone': '+1-555-0100',
            'email': 'engineering@company.com',
            'annual_budget': 2500000.00,
            'employee_count': 0,
            'asset_count': 0
        }
    )
    
    sales_bu, _ = BusinessUnit.objects.get_or_create(
        id='bu-sales',
        defaults={
            'name': 'Sales',
            'code': 'SALES',
            'description': 'Sales and Marketing',
            'level': 1,
            'path': '/Sales',
            'phone': '+1-555-0200',
            'email': 'sales@company.com',
            'annual_budget': 1500000.00,
            'employee_count': 0,
            'asset_count': 0
        }
    )
    
    # Create Device Quality
    new_quality, _ = DeviceQuality.objects.get_or_create(
        id='quality-new',
        defaults={
            'value': 'new',
            'label': 'New',
            'description': 'Brand new condition',
            'display_order': 1
        }
    )
    
    # Create Manufacturers
    apple_mfg, _ = Manufacturer.objects.get_or_create(
        id='mfg-apple',
        defaults={
            'name': 'Apple Inc.',
            'code': 'APL',
            'description': 'Apple Inc. - Technology company',
            'website': 'https://www.apple.com',
            'phone': '+1-408-996-1010',
            'email': 'business@apple.com'
        }
    )
    
    # Create Asset Types
    laptop_type, _ = AssetType.objects.get_or_create(
        id='type-laptop',
        defaults={
            'value': 'laptop',
            'label': 'Laptop',
            'description': 'Portable computer',
            'display_order': 1,
            'is_accessory': False
        }
    )
    
    desktop_type, _ = AssetType.objects.get_or_create(
        id='type-desktop',
        defaults={
            'value': 'desktop',
            'label': 'Desktop Computer',
            'description': 'Desktop computer',
            'display_order': 2,
            'is_accessory': False
        }
    )
    
    # Create Asset Statuses
    in_stock_status, _ = AssetStatus.objects.get_or_create(
        id='status-in-stock',
        defaults={
            'value': 'in_stock',
            'label': 'In Stock',
            'description': 'Available in inventory',
            'display_order': 1,
            'color': 'blue'
        }
    )
    
    deployed_status, _ = AssetStatus.objects.get_or_create(
        id='status-deployed',
        defaults={
            'value': 'deployed',
            'label': 'Deployed',
            'description': 'Currently in use',
            'display_order': 2,
            'color': 'green'
        }
    )
    
    # Create Asset Models
    mbp_model, _ = AssetModel.objects.get_or_create(
        id='model-mbp16-2023',
        defaults={
            'name': 'MacBook Pro 16-inch (2023)',
            'manufacturer_id': apple_mfg.id,
            'asset_type': laptop_type,
            'model_number': 'A2991',
            'description': 'High-performance laptop',
            'specifications': {
                'processor': 'Apple M2 Pro',
                'memory': '16GB Unified Memory',
                'storage': '512GB SSD'
            },
            'pricing': {
                'msrp': 2499.99,
                'cost': 1999.99
            },
            'warranty_duration_months': 12
        }
    )
    
    # Create Employees
    john_employee, _ = Employee.objects.get_or_create(
        id='emp-john-smith',
        defaults={
            'employee_id': 'EMP001',
            'first_name': 'John',
            'last_name': 'Smith',
            'email': 'john.smith@company.com',
            'status': 'active',
            'business_unit': engineering_bu,
            'department': 'Software Engineering',
            'position': 'Senior Software Engineer',
            'hire_date': timezone.now() - timedelta(days=365),
            'phone': '+1-555-0123',
            'work_location': 'Office',
            'office_location': 'Floor 3, Desk 42',
            'badge_id': 'BADGE-001'
        }
    )
    
    jane_employee, _ = Employee.objects.get_or_create(
        id='emp-jane-doe',
        defaults={
            'employee_id': 'EMP002',
            'first_name': 'Jane',
            'last_name': 'Doe',
            'email': 'jane.doe@company.com',
            'status': 'active',
            'business_unit': engineering_bu,
            'department': 'Software Engineering',
            'position': 'Engineering Manager',
            'hire_date': timezone.now() - timedelta(days=730),
            'phone': '+1-555-0124',
            'work_location': 'Office',
            'office_location': 'Floor 3, Office 301',
            'badge_id': 'BADGE-002'
        }
    )
    
    # Create Assets
    asset1, _ = Asset.objects.get_or_create(
        id='asset-001',
        defaults={
            'name': 'MacBook Pro 16-inch',
            'asset_tag': 'APL-00001',
            'status': 'deployed',
            'manufacturer': apple_mfg,
            'asset_model': mbp_model,
            'business_unit': engineering_bu,
            'device_quality': new_quality,
            'serial_number': 'C02XL0ABJG5H',
            'assigned_to': john_employee,
            'user_upn': 'john.smith@company.com',
            'purchase_date': timezone.now() - timedelta(days=30),
            'cost': 2499.99,
            'location': 'Office Floor 3, Desk 42',
            'notes': 'High-performance laptop for senior engineering team',
            'operating_system': 'macOS Sonoma 14.2',
            'cpu': 'Apple M2 Pro',
            'ram': '16GB Unified Memory',
            'storage': '512GB SSD'
        }
    )
    
    # Create Roles
    admin_role, _ = Role.objects.get_or_create(
        id='role-admin',
        defaults={
            'name': 'System Administrator',
            'description': 'Full system access and administration',
            'permissions': [
                'asset.create', 'asset.read', 'asset.update', 'asset.delete',
                'employee.create', 'employee.read', 'employee.update', 'employee.delete',
                'admin.access'
            ]
        }
    )
    
    # Create User Settings
    user_settings, _ = UserSettings.objects.get_or_create(
        id='settings-user-1',
        defaults={
            'user_id': 'user-1',
            'preferences': {'theme': 'light'},
            'theme': 'light',
            'language': 'en',
            'time_zone': 'UTC'
        }
    )
    
    print("Sample data created successfully!")
    print(f"- {Employee.objects.count()} employees")
    print(f"- {BusinessUnit.objects.count()} business units")
    print(f"- {Asset.objects.count()} assets")
    print(f"- {Manufacturer.objects.count()} manufacturers")

if __name__ == '__main__':
    create_sample_data()
