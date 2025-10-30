import os
import django
from django.utils import timezone
import uuid
from datetime import timedelta, datetime
import random
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'packrat.settings')
django.setup()

from employees.models import Employee, EmployeeStatus
from business_units.models import BusinessUnit
from manufacturers.models import Manufacturer, DeviceQuality
from assets.models import AssetType, AssetStatus, AssetModel, Asset

def create_stress_test_data():
    print("🚀 Creating comprehensive stress test data...")
    print("📊 Target: 10 business units, 500 employees, 1000 assets")
    
    # Clear existing data
    print("🧹 Clearing existing data...")
    Asset.objects.all().delete()
    Employee.objects.all().delete()
    BusinessUnit.objects.all().delete()
    Manufacturer.objects.all().delete()
    DeviceQuality.objects.all().delete()
    AssetType.objects.all().delete()
    AssetModel.objects.all().delete()
    AssetStatus.objects.all().delete()
    EmployeeStatus.objects.all().delete()

    # Create EmployeeStatus
    print("👥 Creating employee statuses...")
    statuses = [
        {'id': 'status-active', 'value': 'active', 'label': 'Active', 'display_order': 1},
        {'id': 'status-inactive', 'value': 'inactive', 'label': 'Inactive', 'display_order': 2},
        {'id': 'status-retired', 'value': 'retired', 'label': 'Retired', 'display_order': 3},
    ]
    employee_statuses = {}
    for status_data in statuses:
        status, _ = EmployeeStatus.objects.get_or_create(id=status_data['id'], defaults=status_data)
        employee_statuses[status.id] = status

    # Create DeviceQuality
    print("🔧 Creating device qualities...")
    qualities = [
        {'id': 'dq-new', 'value': 'new', 'label': 'New', 'display_order': 1},
        {'id': 'dq-excellent', 'value': 'excellent', 'label': 'Excellent', 'display_order': 2},
        {'id': 'dq-good', 'value': 'good', 'label': 'Good', 'display_order': 3},
        {'id': 'dq-used', 'value': 'used', 'label': 'Used', 'display_order': 4},
        {'id': 'dq-refurbished', 'value': 'refurbished', 'label': 'Refurbished', 'display_order': 5},
        {'id': 'dq-fair', 'value': 'fair', 'label': 'Fair', 'display_order': 6},
    ]
    device_qualities = {}
    for quality_data in qualities:
        quality, _ = DeviceQuality.objects.get_or_create(id=quality_data['id'], defaults=quality_data)
        device_qualities[quality.id] = quality

    # Create AssetStatus
    print("📊 Creating asset statuses...")
    asset_statuses_data = [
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
    for status_data in asset_statuses_data:
        status, _ = AssetStatus.objects.get_or_create(id=status_data['id'], defaults=status_data)
        asset_statuses[status.value] = status

    # Create Business Units
    print("🏢 Creating business units...")
    business_units = {}
    bu_names = ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance', 'Operations', 'IT', 'Customer Success', 'Product', 'Legal']
    
    for i, name in enumerate(bu_names):
        bu_id = f'bu-{name.lower()}'
        bu, _ = BusinessUnit.objects.get_or_create(
            id=bu_id,
            defaults={
                'name': name,
                'code': name[:3].upper(),
                'description': f'{name} department',
                'level': 1,
                'path': f'/{name}',
                'phone': f'+1-555-{1000+i:04d}',
                'email': f'{name.lower()}@company.com',
                'annual_budget': random.uniform(500000, 3000000),
                'employee_count': 0,
                'asset_count': 0
            }
        )
        business_units[bu_id] = bu

    # Create Manufacturers
    print("🏭 Creating manufacturers...")
    manufacturers = {}
    mfg_data = [
        {'name': 'Apple Inc.', 'code': 'APL'},
        {'name': 'Dell Technologies', 'code': 'DELL'},
        {'name': 'Lenovo Group', 'code': 'LEN'},
        {'name': 'HP Inc.', 'code': 'HP'},
        {'name': 'Microsoft Corporation', 'code': 'MSFT'},
    ]
    
    for mfg_info in mfg_data:
        mfg_id = f'mfg-{mfg_info["code"].lower()}'
        mfg, _ = Manufacturer.objects.get_or_create(
            id=mfg_id,
            defaults={
                'name': mfg_info['name'],
                'code': mfg_info['code'],
                'description': f'{mfg_info["name"]} - Technology company',
                'website': f'https://www.{mfg_info["code"].lower()}.com',
                'phone': f'+1-{random.randint(100, 999)}-{random.randint(100, 999)}-{random.randint(1000, 9999)}',
                'email': f'business@{mfg_info["code"].lower()}.com'
            }
        )
        manufacturers[mfg_id] = mfg

    # Create Asset Types
    print("📱 Creating asset types...")
    asset_types = {}
    type_data = [
        {'value': 'laptop', 'label': 'Laptop', 'is_accessory': False, 'internal_eol_duration': 36},
        {'value': 'desktop', 'label': 'Desktop', 'is_accessory': False, 'internal_eol_duration': 48},
        {'value': 'monitor', 'label': 'Monitor', 'is_accessory': False, 'internal_eol_duration': 60},
        {'value': 'tablet', 'label': 'Tablet', 'is_accessory': False, 'internal_eol_duration': 24},
        {'value': 'phone', 'label': 'Phone', 'is_accessory': False, 'internal_eol_duration': 18},
    ]
    
    for i, type_info in enumerate(type_data):
        type_id = f'type-{type_info["value"]}'
        asset_type, _ = AssetType.objects.get_or_create(
            id=type_id,
            defaults={
                'value': type_info['value'],
                'label': type_info['label'],
                'description': f'{type_info["label"]} device',
                'display_order': i + 1,
                'is_accessory': type_info['is_accessory'],
                'internal_eol_duration': type_info['internal_eol_duration'],
                'post_return_status': 'in_stock'
            }
        )
        asset_types[type_id] = asset_type

    # Create Asset Models
    print("💻 Creating asset models...")
    asset_models = {}
    model_data = [
        {'name': 'MacBook Pro 16-inch', 'manufacturer': 'mfg-apl', 'asset_type': 'type-laptop', 'model_number': 'A2991'},
        {'name': 'MacBook Air 13-inch', 'manufacturer': 'mfg-apl', 'asset_type': 'type-laptop', 'model_number': 'A2338'},
        {'name': 'Dell Latitude 7430', 'manufacturer': 'mfg-dell', 'asset_type': 'type-laptop', 'model_number': 'LAT-7430'},
        {'name': 'Dell OptiPlex 7090', 'manufacturer': 'mfg-dell', 'asset_type': 'type-desktop', 'model_number': 'OPT-7090'},
        {'name': 'Lenovo ThinkPad X1', 'manufacturer': 'mfg-len', 'asset_type': 'type-laptop', 'model_number': 'TP-X1'},
        {'name': 'HP EliteBook 850', 'manufacturer': 'mfg-hp', 'asset_type': 'type-laptop', 'model_number': 'EB-850'},
        {'name': 'Dell UltraSharp 27"', 'manufacturer': 'mfg-dell', 'asset_type': 'type-monitor', 'model_number': 'U2720Q'},
        {'name': 'iPad Pro 12.9"', 'manufacturer': 'mfg-apl', 'asset_type': 'type-tablet', 'model_number': 'A2378'},
        {'name': 'iPhone 15 Pro', 'manufacturer': 'mfg-apl', 'asset_type': 'type-phone', 'model_number': 'A3108'},
    ]
    
    for model_info in model_data:
        model_id = f'model-{model_info["name"].lower().replace(" ", "-").replace('"', "")}'
        model, _ = AssetModel.objects.get_or_create(
            id=model_id,
            defaults={
                'name': model_info['name'],
                'manufacturer_id': manufacturers[model_info['manufacturer']].id,
                'asset_type': asset_types[model_info['asset_type']],
                'model_number': model_info['model_number'],
                'description': f'{model_info["name"]} - Professional device',
                'specifications': {
                    'processor': random.choice(['Intel i7', 'Intel i5', 'Apple M2', 'Apple M2 Pro', 'AMD Ryzen 7']),
                    'memory': random.choice(['8GB', '16GB', '32GB']),
                    'storage': random.choice(['256GB SSD', '512GB SSD', '1TB SSD'])
                },
                'pricing': {
                    'msrp': random.uniform(800, 3000),
                    'cost': random.uniform(600, 2500)
                },
                'warranty_duration_months': random.choice([12, 24, 36]),
                'eol_date': timezone.now().date() + timedelta(days=random.randint(365, 1095)),
                'support_end_date': timezone.now().date() + timedelta(days=random.randint(730, 1825))
            }
        )
        asset_models[model_id] = model

    # Create 500 Employees
    print("👤 Creating 500 employees...")
    employees = []
    departments = ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance', 'Operations', 'IT', 'Customer Success', 'Product', 'Legal']
    positions = ['Manager', 'Senior Engineer', 'Engineer', 'Analyst', 'Director', 'Coordinator', 'Specialist', 'Lead', 'Associate', 'Executive']
    
    for i in range(500):
        emp_id = f'emp-{i+1:04d}'
        
        # Business unit distribution
        bu_weights = {bu_id: 1.0 for bu_id in business_units.keys()}
        bu_id = random.choices(list(bu_weights.keys()), weights=list(bu_weights.values()))[0]
        business_unit = business_units[bu_id]
        
        # Status distribution - mostly active
        status_weights = {'status-active': 0.90, 'status-inactive': 0.05, 'status-retired': 0.05}
        status_id = random.choices(list(status_weights.keys()), weights=list(status_weights.values()))[0]
        status = employee_statuses[status_id]
        
        department = random.choice(departments)
        position = random.choice(positions)
        
        # Generate realistic names
        first_names = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 'Jessica', 'William', 'Ashley', 'James', 'Amanda', 'Christopher', 'Jennifer', 'Daniel', 'Lisa', 'Matthew', 'Nancy', 'Anthony', 'Karen', 'Mark', 'Betty', 'Donald', 'Helen', 'Steven', 'Sandra', 'Paul', 'Donna', 'Andrew', 'Carol', 'Joshua', 'Ruth', 'Kenneth', 'Sharon', 'Kevin', 'Michelle', 'Brian', 'Laura', 'George', 'Sarah', 'Timothy', 'Kimberly', 'Ronald', 'Deborah', 'Jason', 'Dorothy', 'Edward', 'Lisa', 'Jeffrey', 'Nancy']
        last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson', 'Walker', 'Young', 'Allen', 'King', 'Wright', 'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores', 'Green', 'Adams', 'Nelson', 'Baker', 'Hall', 'Rivera', 'Campbell', 'Mitchell', 'Carter', 'Roberts']
        
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        # Ensure unique email by adding employee number
        email = f'{first_name.lower()}.{last_name.lower()}{i+1}@company.com'
        
        # Manager assignment (some employees have managers)
        manager = None
        if random.random() < 0.3 and len(employees) > 10:  # 30% have managers
            manager = random.choice(employees)
        
        employee, _ = Employee.objects.get_or_create(
            id=emp_id,
            defaults={
                'employee_id': f'EMP{i+1:04d}',
                'first_name': first_name,
                'last_name': last_name,
                'email': email,
                'employee_status': status,
                'business_unit': business_unit,
                'department': department,
                'position': position,
                'manager': manager,
                'hire_date': timezone.now() - timedelta(days=random.randint(30, 1095)),
                'termination_date': None if status.value != 'retired' else timezone.now() - timedelta(days=random.randint(1, 365)),
                'phone': f'+1-555-{random.randint(1000, 9999)}',
                'mobile': f'+1-555-{random.randint(1000, 9999)}',
                'work_location': random.choice(['Office', 'Remote', 'Hybrid']),
                'office_location': f'Floor {random.randint(1, 5)}, Desk {random.randint(1, 100)}',
                'badge_id': f'BADGE-{i+1:04d}',
                'access_level': random.choice(['Standard', 'Manager', 'Director', 'Executive'])
            }
        )
        employees.append(employee)
        
    # Create 1000 Assets with proper status distribution and assignments
    print("💻 Creating 1000 assets...")
    assets = []
    
    # Asset status distribution with new statuses
    status_weights = {
        'in_stock': 0.22,              # 22% in stock
        'deployed': 0.68,              # 68% deployed
        'in_repair': 0.05,             # 5% in repair
        'in_staging': 0.02,            # 2% in staging (reduced)
        'pending_qa': 0.015,           # 1.5% pending QA
        'in_qa': 0.01,                 # 1% in QA
        'awaiting_qa': 0.01,           # 1% awaiting QA
        'ready_for_shipment': 0.01,    # 1% ready for shipment
        'awaiting_shipping': 0.01,     # 1% awaiting shipping
        'in_shipping': 0.005,          # 0.5% in shipping
        'retired': 0.015,              # 1.5% retired
        'lost': 0.005,                 # 0.5% lost
        'stolen': 0.005,               # 0.5% stolen
    }
    
    # Pre-assign staging employees to ensure 2-3 assets per employee (fewer employees, more assets each)
    active_employees = [emp for emp in employees if emp.employee_status.value == 'active']
    staging_assignments = {}
    
    # Select only 8-12 employees for staging (instead of many with 1 asset each)
    staging_employee_count = random.randint(8, 12)
    staging_employees = random.sample(active_employees, staging_employee_count)
    
    # Initialize staging assignments (2-3 assets per selected employee)
    for emp in staging_employees:
        staging_assignments[emp.id] = random.randint(2, 3)  # 2-3 assets per employee
    
    for i in range(1000):
        asset_id = f'asset-{i+1:04d}'
        
        # Choose random business unit
        bu_id = random.choice(list(business_units.keys()))
        business_unit = business_units[bu_id]
        
        # Choose random manufacturer and model
        mfg_id = random.choice(list(manufacturers.keys()))
        manufacturer = manufacturers[mfg_id]
        
        # Filter models by manufacturer
        available_models = [model for model in asset_models.values() if model.manufacturer_id == manufacturer.id]
        if not available_models:
            continue
        asset_model = random.choice(available_models)
        
        # Choose device quality
        quality_weights = {'dq-new': 0.3, 'dq-excellent': 0.25, 'dq-good': 0.2, 'dq-used': 0.15, 'dq-refurbished': 0.08, 'dq-fair': 0.02}
        quality_id = random.choices(list(quality_weights.keys()), weights=list(quality_weights.values()))[0]
        device_quality = device_qualities[quality_id]
        
        # Choose status
        status = random.choices(list(status_weights.keys()), weights=list(status_weights.values()))[0]
        
        # Assign to employee based on status
        assigned_to = None
        user_upn = ''
        
        # Statuses that should have assigned users
        assigned_statuses = ['deployed', 'in_staging', 'pending_qa', 'in_qa', 'awaiting_qa', 'ready_for_shipment', 'awaiting_shipping', 'in_shipping']
        
        if status in assigned_statuses:
            if status == 'in_staging':
                # For staging, ensure 1-3 assets per employee
                available_employees = [emp for emp in active_employees if staging_assignments.get(emp.id, 0) > 0]
                if available_employees:
                    assigned_to = random.choice(available_employees)
                    staging_assignments[assigned_to.id] -= 1
                    user_upn = assigned_to.email
            else:
                # For other statuses, assign randomly
                assigned_to = random.choice(active_employees)
                user_upn = assigned_to.email
        
        # Generate asset details
        asset_tag = f'{manufacturer.code}-{i+1:05d}'
        serial_number = f'SN{random.randint(100000, 999999)}'
        
        # Purchase date (within last 3 years)
        purchase_date = timezone.now() - timedelta(days=random.randint(1, 1095))
        
        # Calculate dates based on purchase date
        warranty_end_date = purchase_date + timedelta(days=365)  # 1 year warranty
        end_of_life_date = purchase_date + timedelta(days=1095)  # 3 years EOL
        
        # Location based on status
        location_map = {
            'in_stock': 'Warehouse',
            'deployed': f'Office Floor {random.randint(1, 5)}',
            'in_repair': 'Repair Lab',
            'in_staging': 'Staging Area',
            'pending_qa': 'QA Lab',
            'in_qa': 'QA Lab',
            'awaiting_qa': 'QA Queue',
            'ready_for_shipment': 'Shipping Dock',
            'awaiting_shipping': 'Shipping Queue',
            'in_shipping': 'In Transit',
            'retired': 'Retired Storage',
            'lost': 'Unknown',
            'stolen': 'Unknown'
        }
        
        # Technical specifications
        specs = {
            'mac_address': f'00:1B:44:{random.randint(10, 99)}:{random.randint(10, 99)}:{random.randint(10, 99)}',
            'ip_address': f'192.168.{random.randint(1, 10)}.{random.randint(1, 254)}',
            'operating_system': random.choice(['Windows 11 Pro', 'macOS Sonoma', 'Ubuntu 22.04', 'Windows 10 Pro']),
            'cpu': random.choice(['Intel i7', 'Intel i5', 'Apple M2', 'Apple M2 Pro', 'AMD Ryzen 7']),
            'ram': random.choice(['8GB', '16GB', '32GB']),
            'storage': random.choice(['256GB SSD', '512GB SSD', '1TB SSD']),
            'screen_size': random.choice(['13-inch', '14-inch', '15-inch', '16-inch', '27-inch']),
            'resolution': random.choice(['1920x1080', '2560x1440', '3840x2160', '3456x2234']),
            'battery_health': f'{random.randint(60, 100)}%',
            'wifi_card': random.choice(['Wi-Fi 6', 'Wi-Fi 6E', 'Wi-Fi 5']),
            'bluetooth_version': random.choice(['5.0', '5.1', '5.2', '5.3']),
        }
        
        asset, _ = Asset.objects.get_or_create(
            id=asset_id,
            defaults={
                'name': asset_model.name,
                'asset_tag': asset_tag,
                'status': status,
                'manufacturer': manufacturer,
                'asset_model': asset_model,
                'business_unit': business_unit,
                'device_quality': device_quality,
                'serial_number': serial_number,
                'assigned_to': assigned_to,
                'user_upn': user_upn,
                'purchase_date': purchase_date,
                'end_of_life_date': end_of_life_date,
                'warranty_end_date': warranty_end_date,
                'cost': random.uniform(500, 3000),
                'location': location_map.get(status, 'Unknown'),
                'notes': f'Asset {i+1} - {status.replace("_", " ").title()}',
                'mac_address': specs['mac_address'],
                'ip_address': specs['ip_address'],
                'operating_system': specs['operating_system'],
                'cpu': specs['cpu'],
                'ram': specs['ram'],
                'storage': specs['storage'],
                'screen_size': specs['screen_size'],
                'resolution': specs['resolution'],
                'graphics_card': random.choice(['Intel Iris Xe', 'NVIDIA RTX 3060', 'AMD Radeon RX 6600', 'Apple M2 GPU']),
                'battery_health': specs['battery_health'],
                'wifi_card': specs['wifi_card'],
                'bluetooth_version': specs['bluetooth_version'],
                'usb_ports': random.choice(['2x USB-A, 2x USB-C', '3x USB-A, 1x USB-C', '4x USB-A']),
                'hdmi_ports': random.choice(['1x HDMI', '2x HDMI', 'None']),
                'ethernet_port': random.choice(['RJ-45', 'None']),
                'webcam': random.choice(['720p HD', '1080p HD', '4K']),
                'microphone': random.choice(['Built-in', 'Dual array', 'Studio quality']),
                'speakers': random.choice(['Stereo', 'Quad speakers', 'Six-speaker system']),
                'trackpad': random.choice(['Precision', 'Force Touch', 'Standard']),
                'keyboard': random.choice(['Backlit', 'Mechanical', 'Membrane']),
                'external_monitors': random.randint(0, 3),
                'dock_station': random.choice(['None', 'Dell WD19', 'Thunderbolt 3', 'USB-C']),
                'software_installed': random.sample(['Office 365', 'Chrome', 'Slack', 'VS Code', 'Docker', 'Teams', 'Zoom'], random.randint(2, 5)),
                'encryption_enabled': random.choice([True, False]),
                'firewall_enabled': random.choice([True, False]),
                'antivirus_installed': random.choice([True, False]),
                'last_security_scan': timezone.now() - timedelta(days=random.randint(1, 30)),
                'compliance_status': random.choice(['compliant', 'pending', 'non-compliant']),
                'mdm_enrolled': random.choice([True, False]),
                'mdm_system': random.choice(['Jamf Pro', 'Microsoft Intune', 'VMware Workspace ONE', 'None']),
                'ad_joined': random.choice([True, False]),
                'azure_ad_joined': random.choice([True, False]),
                'intune_enrolled': random.choice([True, False])
            }
        )
        assets.append(asset)
        
    print("✅ Stress test data created successfully!")
    print(f"📊 Final Summary:")
    print(f"  - {Employee.objects.count()} employees")
    print(f"  - {BusinessUnit.objects.count()} business units")
    print(f"  - {Asset.objects.count()} assets")
    print(f"  - {Manufacturer.objects.count()} manufacturers")
    print(f"  - {AssetType.objects.count()} asset types")
    print(f"  - {AssetStatus.objects.count()} asset statuses")
    print(f"  - {AssetModel.objects.count()} asset models")
    print(f"  - {DeviceQuality.objects.count()} device qualities")
    
    # Status breakdown
    print(f"\n📈 Asset Status Breakdown:")
    for status_value in status_weights.keys():
        count = Asset.objects.filter(status=status_value).count()
        assigned_count = Asset.objects.filter(status=status_value, assigned_to__isnull=False).count()
        print(f"  - {status_value}: {count} total ({assigned_count} assigned)")

if __name__ == '__main__':
    create_stress_test_data()