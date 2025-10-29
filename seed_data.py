#!/usr/bin/env python
"""
Seed the database with comprehensive sample data for testing
"""
import os
import sys
import django
from django.utils import timezone
from datetime import datetime, timedelta
import random
import json

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'packrat.settings')
django.setup()

from employees.models import Employee, EmployeeStatus
from business_units.models import BusinessUnit
from manufacturers.models import Manufacturer, DeviceQuality
from assets.models import AssetType, AssetStatus, AssetModel, Asset, AccessoryType
from security.models import Role, UserRole, UserSettings

def create_sample_data():
    print("🚀 Creating comprehensive sample data...")
    
    # Create Employee Statuses
    print("👥 Creating employee statuses...")
    active_status, _ = EmployeeStatus.objects.get_or_create(
        id='status-active',
        defaults={
            'value': 'active',
            'label': 'Active',
            'description': 'Currently employed and active',
            'is_active': True,
            'display_order': 1
        }
    )
    
    inactive_status, _ = EmployeeStatus.objects.get_or_create(
        id='status-inactive',
        defaults={
            'value': 'inactive',
            'label': 'Inactive',
            'description': 'Not currently active',
            'is_active': True,
            'display_order': 2
        }
    )
    
    retired_status, _ = EmployeeStatus.objects.get_or_create(
        id='status-retired',
        defaults={
            'value': 'retired',
            'label': 'Retired',
            'description': 'Retired from the company',
            'is_active': True,
            'display_order': 3
        }
    )
    
    # Create Business Units
    print("🏢 Creating business units...")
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
    
    hr_bu, _ = BusinessUnit.objects.get_or_create(
        id='bu-hr',
        defaults={
            'name': 'Human Resources',
            'code': 'HR',
            'description': 'Human Resources and People Operations',
            'level': 1,
            'path': '/HR',
            'phone': '+1-555-0300',
            'email': 'hr@company.com',
            'annual_budget': 800000.00,
            'employee_count': 0,
            'asset_count': 0
        }
    )
    
    # Create Device Quality
    print("🔧 Creating device qualities...")
    new_quality, _ = DeviceQuality.objects.get_or_create(
        id='quality-new',
        defaults={
            'value': 'new',
            'label': 'New',
            'description': 'Brand new condition',
            'display_order': 1
        }
    )
    
    used_quality, _ = DeviceQuality.objects.get_or_create(
        id='quality-used',
        defaults={
            'value': 'used',
            'label': 'Used',
            'description': 'Previously used but in good condition',
            'display_order': 2
        }
    )
    
    refurbished_quality, _ = DeviceQuality.objects.get_or_create(
        id='quality-refurbished',
        defaults={
            'value': 'refurbished',
            'label': 'Refurbished',
            'description': 'Restored to like-new condition',
            'display_order': 3
        }
    )
    
    # Create Manufacturers
    print("🏭 Creating manufacturers...")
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
    
    dell_mfg, _ = Manufacturer.objects.get_or_create(
        id='mfg-dell',
        defaults={
            'name': 'Dell Technologies',
            'code': 'DELL',
            'description': 'Dell Technologies - Computer hardware company',
            'website': 'https://www.dell.com',
            'phone': '+1-800-999-3355',
            'email': 'business@dell.com'
        }
    )
    
    lenovo_mfg, _ = Manufacturer.objects.get_or_create(
        id='mfg-lenovo',
        defaults={
            'name': 'Lenovo Group Limited',
            'code': 'LEN',
            'description': 'Lenovo - Computer hardware company',
            'website': 'https://www.lenovo.com',
            'phone': '+1-866-426-0911',
            'email': 'business@lenovo.com'
        }
    )
    
    # Create Asset Types
    print("📱 Creating asset types...")
    laptop_type, _ = AssetType.objects.get_or_create(
        id='type-laptop',
        defaults={
            'value': 'laptop',
            'label': 'Laptop',
            'description': 'Portable computer',
            'display_order': 1,
            'is_accessory': False,
            'internal_eol_duration': 36,
            'post_return_status': 'in_stock'
        }
    )
    
    desktop_type, _ = AssetType.objects.get_or_create(
        id='type-desktop',
        defaults={
            'value': 'desktop',
            'label': 'Desktop Computer',
            'description': 'Desktop computer',
            'display_order': 2,
            'is_accessory': False,
            'internal_eol_duration': 48,
            'post_return_status': 'in_stock'
        }
    )
    
    monitor_type, _ = AssetType.objects.get_or_create(
        id='type-monitor',
        defaults={
            'value': 'monitor',
            'label': 'Monitor',
            'description': 'Computer display monitor',
            'display_order': 3,
            'is_accessory': False,
            'internal_eol_duration': 60,
            'post_return_status': 'in_stock'
        }
    )
    
    # Create Asset Statuses
    print("📊 Creating asset statuses...")
    statuses_data = [
        {'id': 'status-in-stock', 'value': 'in_stock', 'label': 'In Stock', 'color': 'blue', 'display_order': 1},
        {'id': 'status-deployed', 'value': 'deployed', 'label': 'Deployed', 'color': 'green', 'display_order': 2},
        {'id': 'status-in-repair', 'value': 'in_repair', 'label': 'In Repair', 'color': 'yellow', 'display_order': 3},
        {'id': 'status-pending-qa', 'value': 'pending_qa', 'label': 'Pending QA', 'color': 'orange', 'display_order': 4},
        {'id': 'status-ready-shipment', 'value': 'ready_for_shipment', 'label': 'Ready for Shipment', 'color': 'purple', 'display_order': 5},
        {'id': 'status-retired', 'value': 'retired', 'label': 'Retired', 'color': 'gray', 'display_order': 6, 'is_final_status': True},
        {'id': 'status-lost', 'value': 'lost', 'label': 'Lost', 'color': 'red', 'display_order': 7, 'is_final_status': True},
        {'id': 'status-stolen', 'value': 'stolen', 'label': 'Stolen', 'color': 'red', 'display_order': 8, 'is_final_status': True},
        {'id': 'status-in-staging', 'value': 'in_staging', 'label': 'In Staging', 'color': 'indigo', 'display_order': 9},
        {'id': 'status-awaiting-qa', 'value': 'awaiting_qa', 'label': 'Awaiting QA', 'color': 'amber', 'display_order': 10},
        {'id': 'status-in-qa', 'value': 'in_qa', 'label': 'In QA', 'color': 'yellow', 'display_order': 11},
        {'id': 'status-awaiting-shipping', 'value': 'awaiting_shipping', 'label': 'Awaiting Shipping', 'color': 'purple', 'display_order': 12},
        {'id': 'status-in-shipping', 'value': 'in_shipping', 'label': 'In Shipping', 'color': 'cyan', 'display_order': 13},
    ]
    
    asset_statuses = {}
    for status_data in statuses_data:
        status, _ = AssetStatus.objects.get_or_create(
            id=status_data['id'],
            defaults=status_data
        )
        asset_statuses[status.value] = status
    
    # Create Accessory Types
    print("🔌 Creating accessory types...")
    mouse_type, _ = AccessoryType.objects.get_or_create(
        id='acc-mouse',
        defaults={
            'value': 'mouse',
            'label': 'Mouse',
            'description': 'Computer mouse',
            'display_order': 1
        }
    )
    
    keyboard_type, _ = AccessoryType.objects.get_or_create(
        id='acc-keyboard',
        defaults={
            'value': 'keyboard',
            'label': 'Keyboard',
            'description': 'Computer keyboard',
            'display_order': 2
        }
    )
    
    # Create Asset Models
    print("💻 Creating asset models...")
    mbp_model, _ = AssetModel.objects.get_or_create(
        id='model-mbp16-2023',
        defaults={
            'name': 'MacBook Pro 16-inch (2023)',
            'manufacturer_id': apple_mfg.id,
            'asset_type': laptop_type,
            'model_number': 'A2991',
            'description': 'High-performance laptop with Apple M2 Pro chip',
            'specifications': {
                'processor': 'Apple M2 Pro',
                'memory': '16GB Unified Memory',
                'storage': '512GB SSD',
                'display': '16.2-inch Liquid Retina XDR',
                'graphics': '19-core GPU',
                'ports': '3x Thunderbolt 4, HDMI, SDXC, MagSafe 3'
            },
            'pricing': {
                'msrp': 2499.99,
                'cost': 1999.99,
                'currency': 'USD'
            },
            'warranty_duration_months': 12,
            'eol_date': timezone.now().date() + timedelta(days=1095),  # 3 years
            'support_end_date': timezone.now().date() + timedelta(days=1825)  # 5 years
        }
    )
    
    dell_laptop_model, _ = AssetModel.objects.get_or_create(
        id='model-dell-latitude-7430',
        defaults={
            'name': 'Dell Latitude 7430',
            'manufacturer_id': dell_mfg.id,
            'asset_type': laptop_type,
            'model_number': 'LAT-7430',
            'description': 'Business laptop with Intel Core i7',
            'specifications': {
                'processor': 'Intel Core i7-1265U',
                'memory': '16GB DDR4',
                'storage': '512GB NVMe SSD',
                'display': '14-inch FHD',
                'graphics': 'Intel Iris Xe',
                'ports': '2x USB-A, 2x USB-C, HDMI, microSD'
            },
            'pricing': {
                'msrp': 1299.99,
                'cost': 999.99,
                'currency': 'USD'
            },
            'warranty_duration_months': 36,
            'eol_date': timezone.now().date() + timedelta(days=1095),
            'support_end_date': timezone.now().date() + timedelta(days=1825)
        }
    )
    
    # Create Employees
    print("👤 Creating employees...")
    john_employee, _ = Employee.objects.get_or_create(
        id='emp-john-smith',
        defaults={
            'employee_id': 'EMP001',
            'first_name': 'John',
            'last_name': 'Smith',
            'email': 'john.smith@company.com',
            'employee_status': active_status,
            'business_unit': engineering_bu,
            'department': 'Software Engineering',
            'position': 'Senior Software Engineer',
            'hire_date': timezone.now() - timedelta(days=365),
            'phone': '+1-555-0123',
            'mobile': '+1-555-0124',
            'work_location': 'Office',
            'office_location': 'Floor 3, Desk 42',
            'badge_id': 'BADGE-001',
            'access_level': 'Standard'
        }
    )
    
    jane_employee, _ = Employee.objects.get_or_create(
        id='emp-jane-doe',
        defaults={
            'employee_id': 'EMP002',
            'first_name': 'Jane',
            'last_name': 'Doe',
            'email': 'jane.doe@company.com',
            'employee_status': active_status,
            'business_unit': engineering_bu,
            'department': 'Software Engineering',
            'position': 'Engineering Manager',
            'manager': john_employee,
            'hire_date': timezone.now() - timedelta(days=730),
            'phone': '+1-555-0125',
            'mobile': '+1-555-0126',
            'work_location': 'Office',
            'office_location': 'Floor 3, Office 301',
            'badge_id': 'BADGE-002',
            'access_level': 'Manager'
        }
    )
    
    sarah_employee, _ = Employee.objects.get_or_create(
        id='emp-sarah-wilson',
        defaults={
            'employee_id': 'EMP003',
            'first_name': 'Sarah',
            'last_name': 'Wilson',
            'email': 'sarah.wilson@company.com',
            'employee_status': active_status,
            'business_unit': sales_bu,
            'department': 'Sales',
            'position': 'Sales Director',
            'hire_date': timezone.now() - timedelta(days=1095),
            'phone': '+1-555-0127',
            'mobile': '+1-555-0128',
            'work_location': 'Office',
            'office_location': 'Floor 2, Office 201',
            'badge_id': 'BADGE-003',
            'access_level': 'Director'
        }
    )
    
    # Create Assets
    print("💻 Creating assets...")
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
            'end_of_life_date': timezone.now() + timedelta(days=1065),  # 3 years from purchase
            'warranty_end_date': timezone.now() + timedelta(days=335),  # 1 year from purchase
            'cost': 2499.99,
            'location': 'Office Floor 3, Desk 42',
            'notes': 'High-performance laptop for senior engineering team',
            'mac_address': '00:1B:44:11:3A:B7',
            'ip_address': '192.168.1.100',
            'operating_system': 'macOS Sonoma 14.2',
            'cpu': 'Apple M2 Pro',
            'ram': '16GB Unified Memory',
            'storage': '512GB SSD',
            'screen_size': '16.2-inch',
            'resolution': '3456x2234',
            'graphics_card': '19-core GPU',
            'battery_health': '100%',
            'wifi_card': 'Wi-Fi 6E (802.11ax)',
            'bluetooth_version': '5.3',
            'usb_ports': '3x Thunderbolt 4',
            'hdmi_ports': '1x HDMI',
            'ethernet_port': 'None (via adapter)',
            'webcam': '1080p FaceTime HD',
            'microphone': 'Studio-quality three-mic array',
            'speakers': 'Six-speaker sound system',
            'trackpad': 'Force Touch trackpad',
            'keyboard': 'Backlit Magic Keyboard',
            'external_monitors': 2,
            'dock_station': 'None',
            'software_installed': ['Xcode', 'VS Code', 'Docker', 'Chrome', 'Slack'],
            'encryption_enabled': True,
            'firewall_enabled': True,
            'antivirus_installed': True,
            'last_security_scan': timezone.now() - timedelta(days=7),
            'compliance_status': 'compliant',
            'mdm_enrolled': True,
            'mdm_system': 'Jamf Pro',
            'ad_joined': False,
            'azure_ad_joined': True,
            'intune_enrolled': True
        }
    )
    
    asset2, _ = Asset.objects.get_or_create(
        id='asset-002',
        defaults={
            'name': 'Dell Latitude 7430',
            'asset_tag': 'DELL-00001',
            'status': 'deployed',
            'manufacturer': dell_mfg,
            'asset_model': dell_laptop_model,
            'business_unit': sales_bu,
            'device_quality': new_quality,
            'serial_number': 'DL123456789',
            'assigned_to': sarah_employee,
            'user_upn': 'sarah.wilson@company.com',
            'purchase_date': timezone.now() - timedelta(days=60),
            'end_of_life_date': timezone.now() + timedelta(days=1035),
            'warranty_end_date': timezone.now() + timedelta(days=1035),
            'cost': 1299.99,
            'location': 'Office Floor 2, Office 201',
            'notes': 'Business laptop for sales team',
            'mac_address': '00:1B:44:11:3A:B8',
            'ip_address': '192.168.1.101',
            'operating_system': 'Windows 11 Pro',
            'cpu': 'Intel Core i7-1265U',
            'ram': '16GB DDR4',
            'storage': '512GB NVMe SSD',
            'screen_size': '14-inch',
            'resolution': '1920x1080',
            'graphics_card': 'Intel Iris Xe',
            'battery_health': '95%',
            'wifi_card': 'Intel Wi-Fi 6E AX211',
            'bluetooth_version': '5.2',
            'usb_ports': '2x USB-A, 2x USB-C',
            'hdmi_ports': '1x HDMI 2.0',
            'ethernet_port': 'RJ-45',
            'webcam': '720p HD',
            'microphone': 'Dual array microphones',
            'speakers': 'Stereo speakers',
            'trackpad': 'Precision touchpad',
            'keyboard': 'Backlit keyboard',
            'external_monitors': 1,
            'dock_station': 'Dell WD19',
            'software_installed': ['Office 365', 'Salesforce', 'Chrome', 'Teams'],
            'encryption_enabled': True,
            'firewall_enabled': True,
            'antivirus_installed': True,
            'last_security_scan': timezone.now() - timedelta(days=3),
            'compliance_status': 'compliant',
            'mdm_enrolled': True,
            'mdm_system': 'Microsoft Intune',
            'ad_joined': True,
            'azure_ad_joined': True,
            'intune_enrolled': True
        }
    )
    
    # Create some assets in different statuses for testing
    asset3, _ = Asset.objects.get_or_create(
        id='asset-003',
        defaults={
            'name': 'MacBook Air 13-inch',
            'asset_tag': 'APL-00002',
            'status': 'in_staging',
            'manufacturer': apple_mfg,
            'asset_model': mbp_model,  # Using same model for simplicity
            'business_unit': engineering_bu,
            'device_quality': new_quality,
            'serial_number': 'C02XL0ABJG6H',
            'assigned_to': jane_employee,
            'user_upn': 'jane.doe@company.com',
            'purchase_date': timezone.now() - timedelta(days=5),
            'cost': 1999.99,
            'location': 'Staging Area',
            'notes': 'New laptop ready for deployment',
            'operating_system': 'macOS Sonoma 14.2',
            'cpu': 'Apple M2',
            'ram': '8GB Unified Memory',
            'storage': '256GB SSD',
            'encryption_enabled': False,
            'firewall_enabled': False,
            'antivirus_installed': False,
            'compliance_status': 'pending'
        }
    )
    
    asset4, _ = Asset.objects.get_or_create(
        id='asset-004',
        defaults={
            'name': 'Dell OptiPlex Desktop',
            'asset_tag': 'DELL-00002',
            'status': 'pending_qa',
            'manufacturer': dell_mfg,
            'asset_model': dell_laptop_model,  # Using same model for simplicity
            'business_unit': hr_bu,
            'device_quality': refurbished_quality,
            'serial_number': 'DL987654321',
            'assigned_to': None,  # Not assigned yet
            'purchase_date': timezone.now() - timedelta(days=10),
            'cost': 899.99,
            'location': 'QA Lab',
            'notes': 'Refurbished desktop awaiting QA approval',
            'operating_system': 'Windows 11 Pro',
            'cpu': 'Intel Core i5-12400',
            'ram': '8GB DDR4',
            'storage': '256GB SSD',
            'encryption_enabled': True,
            'firewall_enabled': True,
            'antivirus_installed': True,
            'compliance_status': 'pending'
        }
    )
    
    # Create Roles
    print("🔐 Creating roles...")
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
    
    manager_role, _ = Role.objects.get_or_create(
        id='role-manager',
        defaults={
            'name': 'Manager',
            'description': 'Manager level access',
            'permissions': [
                'asset.read', 'asset.update',
                'employee.read', 'employee.update'
            ]
        }
    )
    
    # Create User Settings
    print("⚙️ Creating user settings...")
    user_settings, _ = UserSettings.objects.get_or_create(
        id='settings-user-1',
        defaults={
            'user_id': 'user-1',
            'preferences': {
                'theme': 'light',
                'notifications': True,
                'email_alerts': True
            },
            'theme': 'light',
            'language': 'en',
            'time_zone': 'UTC'
        }
    )
    
    print("✅ Sample data created successfully!")
    print(f"📊 Summary:")
    print(f"  - {Employee.objects.count()} employees")
    print(f"  - {BusinessUnit.objects.count()} business units")
    print(f"  - {Asset.objects.count()} assets")
    print(f"  - {Manufacturer.objects.count()} manufacturers")
    print(f"  - {AssetType.objects.count()} asset types")
    print(f"  - {AssetStatus.objects.count()} asset statuses")
    print(f"  - {AssetModel.objects.count()} asset models")
    print(f"  - {DeviceQuality.objects.count()} device qualities")
    print(f"  - {AccessoryType.objects.count()} accessory types")
    print(f"  - {Role.objects.count()} roles")

if __name__ == '__main__':
    create_sample_data()