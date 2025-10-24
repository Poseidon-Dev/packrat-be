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
from assets.models import AssetType, AssetModel, Asset

def create_stress_test_data():
    print("🚀 Creating comprehensive stress test data...")
    print("📊 Target: 15 business units, 3000 employees, 6000 assets")
    
    # Clear existing data
    print("🧹 Clearing existing data...")
    Asset.objects.all().delete()
    Employee.objects.all().delete()
    BusinessUnit.objects.all().delete()
    Manufacturer.objects.all().delete()
    DeviceQuality.objects.all().delete()
    AssetType.objects.all().delete()
    AssetModel.objects.all().delete()
    EmployeeStatus.objects.all().delete()

    # Create EmployeeStatus
    print("👥 Creating employee statuses...")
    statuses = [
        {'id': 'status-active', 'value': 'Active', 'label': 'Active'},
        {'id': 'status-inactive', 'value': 'Inactive', 'label': 'Inactive'},
        {'id': 'status-terminated', 'value': 'Terminated', 'label': 'Terminated'},
        {'id': 'status-on-leave', 'value': 'On Leave', 'label': 'On Leave'},
        {'id': 'status-contractor', 'value': 'Contractor', 'label': 'Contractor'},
    ]
    employee_statuses = {}
    for status_data in statuses:
        status, _ = EmployeeStatus.objects.get_or_create(id=status_data['id'], defaults=status_data)
        employee_statuses[status.id] = status

    # Create DeviceQuality
    print("🔧 Creating device qualities...")
    qualities = [
        {'id': 'dq-new', 'value': 'New', 'label': 'New'},
        {'id': 'dq-used', 'value': 'Used', 'label': 'Used'},
        {'id': 'dq-refurbished', 'value': 'Refurbished', 'label': 'Refurbished'},
        {'id': 'dq-damaged', 'value': 'Damaged', 'label': 'Damaged'},
        {'id': 'dq-excellent', 'value': 'Excellent', 'label': 'Excellent'},
        {'id': 'dq-good', 'value': 'Good', 'label': 'Good'},
        {'id': 'dq-fair', 'value': 'Fair', 'label': 'Fair'},
    ]
    device_qualities = {}
    for quality_data in qualities:
        quality, _ = DeviceQuality.objects.get_or_create(id=quality_data['id'], defaults=quality_data)
        device_qualities[quality.id] = quality

    # Create AssetTypes
    print("📱 Creating asset types...")
    asset_types_data = [
        {'id': 'at-laptop', 'value': 'laptop', 'label': 'Laptop'},
        {'id': 'at-desktop', 'value': 'desktop', 'label': 'Desktop'},
        {'id': 'at-monitor', 'value': 'monitor', 'label': 'Monitor'},
        {'id': 'at-phone', 'value': 'phone', 'label': 'Phone'},
        {'id': 'at-tablet', 'value': 'tablet', 'label': 'Tablet'},
        {'id': 'at-docking-station', 'value': 'docking_station', 'label': 'Docking Station'},
        {'id': 'at-keyboard', 'value': 'keyboard', 'label': 'Keyboard'},
        {'id': 'at-mouse', 'value': 'mouse', 'label': 'Mouse'},
        {'id': 'at-headset', 'value': 'headset', 'label': 'Headset'},
        {'id': 'at-webcam', 'value': 'webcam', 'label': 'Webcam'},
    ]
    asset_types = {}
    for at_data in asset_types_data:
        at, _ = AssetType.objects.get_or_create(id=at_data['id'], defaults=at_data)
        asset_types[at.id] = at

    # Create Manufacturers
    print("🏭 Creating manufacturers...")
    manufacturers_data = [
        {'id': 'mfg-apple', 'name': 'Apple Inc.', 'code': 'APL', 'website': 'https://www.apple.com'},
        {'id': 'mfg-dell', 'name': 'Dell Technologies', 'code': 'DELL', 'website': 'https://www.dell.com'},
        {'id': 'mfg-hp', 'name': 'HP Inc.', 'code': 'HP', 'website': 'https://www.hp.com'},
        {'id': 'mfg-lenovo', 'name': 'Lenovo', 'code': 'LEN', 'website': 'https://www.lenovo.com'},
        {'id': 'mfg-microsoft', 'name': 'Microsoft', 'code': 'MSFT', 'website': 'https://www.microsoft.com'},
        {'id': 'mfg-samsung', 'name': 'Samsung Electronics', 'code': 'SAM', 'website': 'https://www.samsung.com'},
        {'id': 'mfg-asus', 'name': 'ASUS', 'code': 'ASUS', 'website': 'https://www.asus.com'},
        {'id': 'mfg-logitech', 'name': 'Logitech', 'code': 'LOG', 'website': 'https://www.logitech.com'},
        {'id': 'mfg-cisco', 'name': 'Cisco Systems', 'code': 'CIS', 'website': 'https://www.cisco.com'},
        {'id': 'mfg-jabra', 'name': 'Jabra', 'code': 'JAB', 'website': 'https://www.jabra.com'},
    ]
    manufacturers = {}
    for mfg_data in manufacturers_data:
        mfg, _ = Manufacturer.objects.get_or_create(id=mfg_data['id'], defaults=mfg_data)
        manufacturers[mfg.id] = mfg

    # Create 15 Business Units
    print("🏢 Creating 15 business units...")
    business_units_data = [
        {'id': 'bu-engineering', 'name': 'Engineering', 'code': 'ENG', 'description': 'Software Engineering and Development', 'email': 'engineering@company.com', 'phone': '+1-555-0100', 'annual_budget': 5000000.00, 'country': 'USA'},
        {'id': 'bu-sales', 'name': 'Sales', 'code': 'SALES', 'description': 'Sales and Marketing', 'email': 'sales@company.com', 'phone': '+1-555-0200', 'annual_budget': 3000000.00, 'country': 'USA'},
        {'id': 'bu-hr', 'name': 'Human Resources', 'code': 'HR', 'description': 'Human Resources Department', 'email': 'hr@company.com', 'phone': '+1-555-0300', 'annual_budget': 1500000.00, 'country': 'USA'},
        {'id': 'bu-finance', 'name': 'Finance', 'code': 'FIN', 'description': 'Finance and Accounting', 'email': 'finance@company.com', 'phone': '+1-555-0400', 'annual_budget': 2000000.00, 'country': 'USA'},
        {'id': 'bu-operations', 'name': 'Operations', 'code': 'OPS', 'description': 'Company Operations and Logistics', 'email': 'operations@company.com', 'phone': '+1-555-0500', 'annual_budget': 4000000.00, 'country': 'USA'},
        {'id': 'bu-marketing', 'name': 'Marketing', 'code': 'MKT', 'description': 'Marketing and Communications', 'email': 'marketing@company.com', 'phone': '+1-555-0600', 'annual_budget': 2500000.00, 'country': 'USA'},
        {'id': 'bu-legal', 'name': 'Legal', 'code': 'LEG', 'description': 'Legal and Compliance', 'email': 'legal@company.com', 'phone': '+1-555-0700', 'annual_budget': 1200000.00, 'country': 'USA'},
        {'id': 'bu-it', 'name': 'Information Technology', 'code': 'IT', 'description': 'IT Infrastructure and Support', 'email': 'it@company.com', 'phone': '+1-555-0800', 'annual_budget': 3500000.00, 'country': 'USA'},
        {'id': 'bu-security', 'name': 'Security', 'code': 'SEC', 'description': 'Information Security', 'email': 'security@company.com', 'phone': '+1-555-0900', 'annual_budget': 1800000.00, 'country': 'USA'},
        {'id': 'bu-research', 'name': 'Research & Development', 'code': 'R&D', 'description': 'Research and Development', 'email': 'research@company.com', 'phone': '+1-555-1000', 'annual_budget': 6000000.00, 'country': 'USA'},
        {'id': 'bu-customer-success', 'name': 'Customer Success', 'code': 'CS', 'description': 'Customer Success and Support', 'email': 'customersuccess@company.com', 'phone': '+1-555-1100', 'annual_budget': 2200000.00, 'country': 'USA'},
        {'id': 'bu-product', 'name': 'Product Management', 'code': 'PM', 'description': 'Product Management and Strategy', 'email': 'product@company.com', 'phone': '+1-555-1200', 'annual_budget': 2800000.00, 'country': 'USA'},
        {'id': 'bu-quality', 'name': 'Quality Assurance', 'code': 'QA', 'description': 'Quality Assurance and Testing', 'email': 'qa@company.com', 'phone': '+1-555-1300', 'annual_budget': 1600000.00, 'country': 'USA'},
        {'id': 'bu-data', 'name': 'Data Analytics', 'code': 'DATA', 'description': 'Data Science and Analytics', 'email': 'data@company.com', 'phone': '+1-555-1400', 'annual_budget': 1900000.00, 'country': 'USA'},
        {'id': 'bu-facilities', 'name': 'Facilities', 'code': 'FAC', 'description': 'Facilities and Workplace Management', 'email': 'facilities@company.com', 'phone': '+1-555-1500', 'annual_budget': 800000.00, 'country': 'USA'},
    ]
    business_units = {}
    for bu_data in business_units_data:
        bu, _ = BusinessUnit.objects.get_or_create(id=bu_data['id'], defaults=bu_data)
        business_units[bu.id] = bu

    # Create Asset Models
    print("💻 Creating asset models...")
    asset_models_data = [
        # Apple Laptops
        {'id': 'model-mbp16-2023', 'name': 'MacBook Pro 16-inch (2023)', 'manufacturer_id': manufacturers['mfg-apple'].id, 'asset_type': asset_types['at-laptop'], 'model_number': 'A2991'},
        {'id': 'model-mbp14-2023', 'name': 'MacBook Pro 14-inch (2023)', 'manufacturer_id': manufacturers['mfg-apple'].id, 'asset_type': asset_types['at-laptop'], 'model_number': 'A2779'},
        {'id': 'model-mba13-2022', 'name': 'MacBook Air 13-inch (2022)', 'manufacturer_id': manufacturers['mfg-apple'].id, 'asset_type': asset_types['at-laptop'], 'model_number': 'A2681'},
        {'id': 'model-mba15-2023', 'name': 'MacBook Air 15-inch (2023)', 'manufacturer_id': manufacturers['mfg-apple'].id, 'asset_type': asset_types['at-laptop'], 'model_number': 'A2948'},
        
        # Dell Laptops
        {'id': 'model-dell-xps15', 'name': 'Dell XPS 15', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-laptop'], 'model_number': '9530'},
        {'id': 'model-dell-xps13', 'name': 'Dell XPS 13', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-laptop'], 'model_number': '9320'},
        {'id': 'model-dell-latitude', 'name': 'Dell Latitude 7420', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-laptop'], 'model_number': '7420'},
        {'id': 'model-dell-precision', 'name': 'Dell Precision 5560', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-laptop'], 'model_number': '5560'},
        
        # HP Laptops
        {'id': 'model-hp-elitebook', 'name': 'HP EliteBook 840 G10', 'manufacturer_id': manufacturers['mfg-hp'], 'asset_type': asset_types['at-laptop'], 'model_number': '840G10'},
        {'id': 'model-hp-spectre', 'name': 'HP Spectre x360 14', 'manufacturer_id': manufacturers['mfg-hp'], 'asset_type': asset_types['at-laptop'], 'model_number': '14-ef0000'},
        {'id': 'model-hp-pavilion', 'name': 'HP Pavilion 15', 'manufacturer_id': manufacturers['mfg-hp'], 'asset_type': asset_types['at-laptop'], 'model_number': '15-eg2000'},
        
        # Lenovo Laptops
        {'id': 'model-lenovo-thinkpad', 'name': 'Lenovo ThinkPad X1 Carbon', 'manufacturer_id': manufacturers['mfg-lenovo'], 'asset_type': asset_types['at-laptop'], 'model_number': 'Gen 11'},
        {'id': 'model-lenovo-yoga', 'name': 'Lenovo Yoga 9i', 'manufacturer_id': manufacturers['mfg-lenovo'], 'asset_type': asset_types['at-laptop'], 'model_number': '14ITL5'},
        {'id': 'model-lenovo-ideapad', 'name': 'Lenovo IdeaPad 5', 'manufacturer_id': manufacturers['mfg-lenovo'], 'asset_type': asset_types['at-laptop'], 'model_number': '15ITL05'},
        
        # Microsoft Laptops
        {'id': 'model-ms-surface-laptop', 'name': 'Microsoft Surface Laptop 5', 'manufacturer_id': manufacturers['mfg-microsoft'], 'asset_type': asset_types['at-laptop'], 'model_number': '1951'},
        {'id': 'model-ms-surface-pro', 'name': 'Microsoft Surface Pro 9', 'manufacturer_id': manufacturers['mfg-microsoft'], 'asset_type': asset_types['at-tablet'], 'model_number': '1960'},
        
        # Desktops
        {'id': 'model-dell-optiplex', 'name': 'Dell OptiPlex 7010', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-desktop'], 'model_number': '7010'},
        {'id': 'model-hp-prodesk', 'name': 'HP ProDesk 600 G9', 'manufacturer_id': manufacturers['mfg-hp'], 'asset_type': asset_types['at-desktop'], 'model_number': '600G9'},
        {'id': 'model-lenovo-thinkcentre', 'name': 'Lenovo ThinkCentre M920', 'manufacturer_id': manufacturers['mfg-lenovo'], 'asset_type': asset_types['at-desktop'], 'model_number': 'M920'},
        {'id': 'model-imac-24', 'name': 'iMac 24-inch (2023)', 'manufacturer_id': manufacturers['mfg-apple'], 'asset_type': asset_types['at-desktop'], 'model_number': 'A2848'},
        
        # Monitors
        {'id': 'model-dell-ultrasharp-27', 'name': 'Dell UltraSharp 27 4K', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-monitor'], 'model_number': 'U2723QE'},
        {'id': 'model-dell-ultrasharp-24', 'name': 'Dell UltraSharp 24', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-monitor'], 'model_number': 'U2422HX'},
        {'id': 'model-hp-elitedisplay', 'name': 'HP EliteDisplay E243m', 'manufacturer_id': manufacturers['mfg-hp'], 'asset_type': asset_types['at-monitor'], 'model_number': 'E243m'},
        {'id': 'model-samsung-monitor', 'name': 'Samsung 27" 4K Monitor', 'manufacturer_id': manufacturers['mfg-samsung'], 'asset_type': asset_types['at-monitor'], 'model_number': 'LU27R550'},
        
        # Phones
        {'id': 'model-iphone15-pro', 'name': 'iPhone 15 Pro', 'manufacturer_id': manufacturers['mfg-apple'], 'asset_type': asset_types['at-phone'], 'model_number': 'A3101'},
        {'id': 'model-iphone15', 'name': 'iPhone 15', 'manufacturer_id': manufacturers['mfg-apple'], 'asset_type': asset_types['at-phone'], 'model_number': 'A3090'},
        {'id': 'model-samsung-galaxy', 'name': 'Samsung Galaxy S24', 'manufacturer_id': manufacturers['mfg-samsung'], 'asset_type': asset_types['at-phone'], 'model_number': 'SM-S921B'},
        
        # Tablets
        {'id': 'model-ipad-pro', 'name': 'iPad Pro 12.9-inch', 'manufacturer_id': manufacturers['mfg-apple'], 'asset_type': asset_types['at-tablet'], 'model_number': 'A2436'},
        {'id': 'model-ipad-air', 'name': 'iPad Air (5th generation)', 'manufacturer_id': manufacturers['mfg-apple'], 'asset_type': asset_types['at-tablet'], 'model_number': 'A2588'},
        {'id': 'model-samsung-tab', 'name': 'Samsung Galaxy Tab S9', 'manufacturer_id': manufacturers['mfg-samsung'], 'asset_type': asset_types['at-tablet'], 'model_number': 'SM-X910'},
        
        # Docking Stations
        {'id': 'model-dell-dock', 'name': 'Dell WD19TB Thunderbolt Dock', 'manufacturer_id': manufacturers['mfg-dell'], 'asset_type': asset_types['at-docking-station'], 'model_number': 'WD19TB'},
        {'id': 'model-hp-dock', 'name': 'HP Thunderbolt Dock G4', 'manufacturer_id': manufacturers['mfg-hp'], 'asset_type': asset_types['at-docking-station'], 'model_number': '5TW10AA'},
        {'id': 'model-cal-digit-dock', 'name': 'CalDigit TS3 Plus', 'manufacturer_id': manufacturers['mfg-logitech'], 'asset_type': asset_types['at-docking-station'], 'model_number': 'TS3PLUS'},
        
        # Keyboards
        {'id': 'model-apple-keyboard', 'name': 'Apple Magic Keyboard', 'manufacturer_id': manufacturers['mfg-apple'], 'asset_type': asset_types['at-keyboard'], 'model_number': 'A1644'},
        {'id': 'model-logitech-keyboard', 'name': 'Logitech MX Keys', 'manufacturer_id': manufacturers['mfg-logitech'], 'asset_type': asset_types['at-keyboard'], 'model_number': '920-009565'},
        {'id': 'model-microsoft-keyboard', 'name': 'Microsoft Surface Keyboard', 'manufacturer_id': manufacturers['mfg-microsoft'], 'asset_type': asset_types['at-keyboard'], 'model_number': '1776'},
        
        # Mice
        {'id': 'model-apple-mouse', 'name': 'Apple Magic Mouse', 'manufacturer_id': manufacturers['mfg-apple'], 'asset_type': asset_types['at-mouse'], 'model_number': 'A1657'},
        {'id': 'model-logitech-mouse', 'name': 'Logitech MX Master 3', 'manufacturer_id': manufacturers['mfg-logitech'], 'asset_type': asset_types['at-mouse'], 'model_number': '910-005805'},
        {'id': 'model-microsoft-mouse', 'name': 'Microsoft Surface Mouse', 'manufacturer_id': manufacturers['mfg-microsoft'], 'asset_type': asset_types['at-mouse'], 'model_number': '1850'},
        
        # Headsets
        {'id': 'model-jabra-headset', 'name': 'Jabra Evolve2 85', 'manufacturer_id': manufacturers['mfg-jabra'], 'asset_type': asset_types['at-headset'], 'model_number': 'Evolve2 85'},
        {'id': 'model-logitech-headset', 'name': 'Logitech Zone Wireless', 'manufacturer_id': manufacturers['mfg-logitech'], 'asset_type': asset_types['at-headset'], 'model_number': '981-000988'},
        {'id': 'model-cisco-headset', 'name': 'Cisco 730 Headset', 'manufacturer_id': manufacturers['mfg-cisco'], 'asset_type': asset_types['at-headset'], 'model_number': '730'},
        
        # Webcams
        {'id': 'model-logitech-webcam', 'name': 'Logitech C920 HD Pro', 'manufacturer_id': manufacturers['mfg-logitech'], 'asset_type': asset_types['at-webcam'], 'model_number': '960-001176'},
        {'id': 'model-microsoft-webcam', 'name': 'Microsoft LifeCam HD-3000', 'manufacturer_id': manufacturers['mfg-microsoft'], 'asset_type': asset_types['at-webcam'], 'model_number': 'HD-3000'},
    ]
    asset_models = {}
    for am_data in asset_models_data:
        am, _ = AssetModel.objects.get_or_create(id=am_data['id'], defaults=am_data)
        asset_models[am.id] = am

    # Generate realistic names
    first_names = [
        'James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda', 'William', 'Elizabeth',
        'David', 'Barbara', 'Richard', 'Susan', 'Joseph', 'Jessica', 'Thomas', 'Sarah', 'Christopher', 'Karen',
        'Charles', 'Nancy', 'Daniel', 'Lisa', 'Matthew', 'Betty', 'Anthony', 'Helen', 'Mark', 'Sandra',
        'Donald', 'Donna', 'Steven', 'Carol', 'Paul', 'Ruth', 'Andrew', 'Sharon', 'Joshua', 'Michelle',
        'Kenneth', 'Laura', 'Kevin', 'Sarah', 'Brian', 'Kimberly', 'George', 'Deborah', 'Edward', 'Dorothy',
        'Ronald', 'Amy', 'Timothy', 'Angela', 'Jason', 'Ashley', 'Jeffrey', 'Brenda', 'Ryan', 'Emma',
        'Jacob', 'Olivia', 'Gary', 'Cynthia', 'Nicholas', 'Marie', 'Eric', 'Janet', 'Jonathan', 'Catherine',
        'Stephen', 'Frances', 'Larry', 'Christine', 'Justin', 'Samantha', 'Scott', 'Debra', 'Brandon', 'Rachel',
        'Benjamin', 'Carolyn', 'Samuel', 'Janet', 'Gregory', 'Virginia', 'Alexander', 'Maria', 'Patrick', 'Heather',
        'Jack', 'Diane', 'Dennis', 'Julie', 'Jerry', 'Joyce', 'Tyler', 'Victoria', 'Aaron', 'Kelly',
        'Jose', 'Christina', 'Henry', 'Joan', 'Adam', 'Evelyn', 'Nathan', 'Judith', 'Douglas', 'Megan',
        'Peter', 'Cheryl', 'Zachary', 'Mildred', 'Kyle', 'Katherine', 'Noah', 'Joan', 'Alan', 'Teresa',
        'Ethan', 'Gloria', 'Jeremy', 'Andrea', 'Keith', 'Hannah', 'Christian', 'Jacqueline', 'Austin', 'Martha',
        'Sean', 'Gloria', 'Mason', 'Teresa', 'Wayne', 'Sara', 'Ralph', 'Janice', 'Roy', 'Julia',
        'Eugene', 'Marie', 'Louis', 'Judith', 'Philip', 'Paula', 'Bobby', 'Alice', 'Johnny', 'Jacqueline'
    ]
    
    last_names = [
        'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
        'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin',
        'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson',
        'Walker', 'Young', 'Allen', 'King', 'Wright', 'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores',
        'Green', 'Adams', 'Nelson', 'Baker', 'Hall', 'Rivera', 'Campbell', 'Mitchell', 'Carter', 'Roberts',
        'Gomez', 'Phillips', 'Evans', 'Turner', 'Diaz', 'Parker', 'Cruz', 'Edwards', 'Collins', 'Reyes',
        'Stewart', 'Morris', 'Morales', 'Murphy', 'Cook', 'Rogers', 'Gutierrez', 'Ortiz', 'Morgan', 'Cooper',
        'Peterson', 'Bailey', 'Reed', 'Kelly', 'Howard', 'Ramos', 'Kim', 'Cox', 'Ward', 'Richardson',
        'Watson', 'Brooks', 'Chavez', 'Wood', 'James', 'Bennett', 'Gray', 'Mendoza', 'Ruiz', 'Hughes',
        'Price', 'Alvarez', 'Castillo', 'Sanders', 'Patel', 'Myers', 'Long', 'Ross', 'Foster', 'Jimenez'
    ]

    departments = [
        'Engineering', 'Sales', 'Marketing', 'Human Resources', 'Finance', 'Operations', 'Legal', 'IT',
        'Security', 'Research & Development', 'Customer Success', 'Product Management', 'Quality Assurance',
        'Data Analytics', 'Facilities', 'Business Development', 'Customer Support', 'Design', 'DevOps',
        'Project Management', 'Training', 'Compliance', 'Procurement', 'Administration'
    ]

    positions = [
        'Software Engineer', 'Senior Software Engineer', 'Staff Engineer', 'Principal Engineer', 'Engineering Manager',
        'Sales Representative', 'Senior Sales Rep', 'Sales Manager', 'Sales Director', 'Account Executive',
        'Marketing Specialist', 'Marketing Manager', 'Marketing Director', 'Content Manager', 'Brand Manager',
        'HR Specialist', 'HR Manager', 'HR Director', 'Recruiter', 'Benefits Coordinator',
        'Financial Analyst', 'Senior Financial Analyst', 'Finance Manager', 'Controller', 'CFO',
        'Operations Manager', 'Operations Director', 'Process Manager', 'Supply Chain Manager', 'Logistics Coordinator',
        'Legal Counsel', 'Senior Legal Counsel', 'Legal Director', 'Compliance Officer', 'Paralegal',
        'IT Support Specialist', 'Senior IT Support', 'IT Manager', 'Systems Administrator', 'Network Engineer',
        'Security Analyst', 'Security Manager', 'Security Director', 'Compliance Manager', 'Risk Manager',
        'Research Scientist', 'Senior Research Scientist', 'Research Manager', 'Data Scientist', 'ML Engineer',
        'Customer Success Manager', 'Customer Support Rep', 'Technical Support', 'Customer Success Director',
        'Product Manager', 'Senior Product Manager', 'Product Director', 'Product Owner', 'Product Analyst',
        'QA Engineer', 'Senior QA Engineer', 'QA Manager', 'Test Automation Engineer', 'QA Director',
        'Data Analyst', 'Senior Data Analyst', 'Data Engineer', 'Business Intelligence Analyst', 'Data Manager',
        'Facilities Manager', 'Facilities Coordinator', 'Office Manager', 'Receptionist', 'Administrative Assistant'
    ]

    # Create 3000 Employees
    print("👥 Creating 3000 employees...")
    employees = []
    for i in range(3000):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        employee_id = f"EMP{i+1:04d}"
        email = f"{first_name.lower()}.{last_name.lower()}{i+1}@company.com"
        
        # Distribute employees across business units (some units get more employees)
        bu_weights = {
            'bu-engineering': 0.25,  # 25% - largest department
            'bu-sales': 0.15,        # 15%
            'bu-operations': 0.12,   # 12%
            'bu-it': 0.10,           # 10%
            'bu-marketing': 0.08,    # 8%
            'bu-customer-success': 0.08,  # 8%
            'bu-product': 0.07,       # 7%
            'bu-finance': 0.05,      # 5%
            'bu-hr': 0.04,           # 4%
            'bu-research': 0.03,     # 3%
            'bu-quality': 0.02,      # 2%
            'bu-data': 0.01,        # 1%
            'bu-legal': 0.00,        # 0% - small department
            'bu-security': 0.00,    # 0% - small department
            'bu-facilities': 0.00,  # 0% - small department
        }
        
        bu_id = random.choices(list(bu_weights.keys()), weights=list(bu_weights.values()))[0]
        business_unit = business_units[bu_id]
        
        # Status distribution
        status_weights = {'status-active': 0.85, 'status-inactive': 0.05, 'status-terminated': 0.05, 'status-on-leave': 0.03, 'status-contractor': 0.02}
        status_id = random.choices(list(status_weights.keys()), weights=list(status_weights.values()))[0]
        status = employee_statuses[status_id]
        
        department = random.choice(departments)
        position = random.choice(positions)
        
        # Hire date - spread over last 5 years
        hire_date = timezone.now() - timedelta(days=random.randint(1, 1825))
        
        work_locations = ['Office', 'Remote', 'Hybrid']
        work_location = random.choices(work_locations, weights=[0.4, 0.4, 0.2])[0]
        
        office_location = f"Floor {random.randint(1, 10)}, {'Desk' if work_location == 'Office' else 'Office'} {random.randint(1, 100)}" if work_location != 'Remote' else ''
        
        employee = Employee.objects.create(
            id=f'emp-{employee_id.lower()}',
            employee_id=employee_id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            status=status,
            business_unit=business_unit,
            department=department,
            position=position,
            hire_date=hire_date,
            phone=f'+1-555-{random.randint(1000, 9999)}',
            work_location=work_location,
            office_location=office_location,
            badge_id=f'BADGE-{employee_id}',
            access_level=random.choice(['Standard', 'Elevated', 'Administrative']),
            is_active=status.value == 'Active'
        )
        employees.append(employee)
        
        if (i + 1) % 500 == 0:
            print(f"  Created {i + 1} employees...")

    # Create 6000 Assets
    print("💻 Creating 6000 assets...")
    assets = []
    
    # Asset status distribution (10% in stock as requested)
    status_weights = {
        'in_stock': 0.10,           # 10% in stock
        'deployed': 0.70,           # 70% deployed
        'in_repair': 0.05,          # 5% in repair
        'pending_qa': 0.05,         # 5% pending QA
        'ready_for_shipment': 0.03, # 3% ready for shipment
        'retired': 0.04,            # 4% retired
        'lost': 0.02,              # 2% lost
        'stolen': 0.01,            # 1% stolen
    }
    
    # Asset type distribution
    type_weights = {
        'at-laptop': 0.40,          # 40% laptops
        'at-desktop': 0.20,         # 20% desktops
        'at-monitor': 0.15,         # 15% monitors
        'at-docking-station': 0.08, # 8% docking stations
        'at-phone': 0.05,           # 5% phones
        'at-tablet': 0.04,          # 4% tablets
        'at-keyboard': 0.03,        # 3% keyboards
        'at-mouse': 0.03,           # 3% mice
        'at-headset': 0.01,         # 1% headsets
        'at-webcam': 0.01,          # 1% webcams
    }
    
    for i in range(6000):
        asset_id = f'asset-{i+1:05d}'
        
        # Choose asset type based on weights
        asset_type_id = random.choices(list(type_weights.keys()), weights=list(type_weights.values()))[0]
        asset_type = asset_types[asset_type_id]
        
        # Choose model based on asset type
        available_models = [model for model in asset_models.values() if model.asset_type == asset_type]
        if not available_models:
            continue
        asset_model = random.choice(available_models)
        manufacturer_id = str(asset_model.manufacturer_id)
        # Find manufacturer by name since manufacturer_id contains the name
        manufacturer = None
        for mfg in manufacturers.values():
            if mfg.name == manufacturer_id:
                manufacturer = mfg
                break
        if not manufacturer:
            print(f"Warning: Could not find manufacturer with name: {manufacturer_id}")
            continue
        
        # Choose business unit (weighted towards larger departments)
        bu_id = random.choices(list(business_units.keys()), weights=[0.25, 0.15, 0.12, 0.10, 0.08, 0.08, 0.07, 0.05, 0.04, 0.03, 0.02, 0.01, 0.00, 0.00, 0.00])[0]
        business_unit = business_units[bu_id]
        
        # Choose device quality
        quality_weights = {'dq-new': 0.3, 'dq-excellent': 0.25, 'dq-good': 0.2, 'dq-used': 0.15, 'dq-refurbished': 0.08, 'dq-fair': 0.02, 'dq-damaged': 0.00}
        quality_id = random.choices(list(quality_weights.keys()), weights=list(quality_weights.values()))[0]
        device_quality = device_qualities[quality_id]
        
        # Choose status
        status = random.choices(list(status_weights.keys()), weights=list(status_weights.values()))[0]
        
        # Assign to employee if deployed
        assigned_to = None
        user_upn = ''
        if status == 'deployed' and random.random() < 0.85:  # 85% of deployed assets are assigned
            assigned_employee = random.choice(employees)
            assigned_to = assigned_employee
            user_upn = assigned_employee.email
        
        # Generate asset tag
        asset_tag = f"{manufacturer.code}-{i+1:05d}"
        
        # Generate serial number
        serial_prefixes = {
            'mfg-apple': 'C02XL0ABJG5',
            'mfg-dell': 'ABCDEF',
            'mfg-hp': 'GHIJKL',
            'mfg-lenovo': 'STUVWX',
            'mfg-microsoft': 'YZABCD',
            'mfg-samsung': 'MNOPQR',
            'mfg-asus': 'EFGHIJ',
            'mfg-logitech': 'KLMNOP',
            'mfg-cisco': 'QRSTUV',
            'mfg-jabra': 'WXYZAB',
        }
        serial_prefix = serial_prefixes.get(manufacturer.id, 'SERIAL')
        serial_number = f"{serial_prefix}{random.randint(100000, 999999)}"
        
        # Purchase date - spread over last 3 years
        purchase_date = timezone.now() - timedelta(days=random.randint(1, 1095))
        
        # Cost based on asset type and model
        base_costs = {
            'at-laptop': (800, 3000),
            'at-desktop': (500, 2000),
            'at-monitor': (200, 800),
            'at-docking-station': (100, 300),
            'at-phone': (400, 1200),
            'at-tablet': (300, 1000),
            'at-keyboard': (50, 200),
            'at-mouse': (20, 100),
            'at-headset': (50, 300),
            'at-webcam': (30, 150),
        }
        cost_range = base_costs.get(asset_type_id, (50, 500))
        cost = round(random.uniform(cost_range[0], cost_range[1]), 2)
        
        # Location
        if status == 'deployed' and assigned_to:
            location = f"Office Floor {random.randint(1, 10)}, Desk {random.randint(1, 100)}"
        elif status == 'in_stock':
            location = "IT Storage"
        elif status == 'in_repair':
            location = "Repair Shop"
        elif status == 'pending_qa':
            location = "QA Lab"
        else:
            location = "Warehouse"
        
        # Technical specifications (for laptops and desktops)
        operating_system = ''
        cpu = ''
        ram = ''
        storage = ''
        
        if asset_type_id in ['at-laptop', 'at-desktop']:
            if manufacturer.id == 'mfg-apple':
                operating_system = random.choice(['macOS Sonoma 14.2', 'macOS Ventura 13.6', 'macOS Monterey 12.7'])
                cpu = random.choice(['Apple M2 Pro', 'Apple M2', 'Apple M1 Pro', 'Apple M1'])
                ram = random.choice(['8GB Unified Memory', '16GB Unified Memory', '32GB Unified Memory'])
                storage = random.choice(['256GB SSD', '512GB SSD', '1TB SSD', '2TB SSD'])
            else:
                operating_system = random.choice(['Windows 11 Pro', 'Windows 10 Pro', 'Ubuntu 22.04 LTS'])
                cpu = random.choice(['Intel Core i5', 'Intel Core i7', 'Intel Core i9', 'AMD Ryzen 5', 'AMD Ryzen 7'])
                ram = random.choice(['8GB DDR4', '16GB DDR4', '32GB DDR4', '64GB DDR4'])
                storage = random.choice(['256GB SSD', '512GB SSD', '1TB SSD', '2TB SSD'])
        
        # Create asset
        asset = Asset.objects.create(
            id=asset_id,
            name=f"{asset_model.name} - {asset_tag}",
            asset_tag=asset_tag,
            status=status,
            manufacturer=manufacturer,
            asset_model=asset_model,
            business_unit=business_unit,
            device_quality=device_quality,
            serial_number=serial_number,
            assigned_to=assigned_to,
            user_upn=user_upn,
            purchase_date=purchase_date,
            cost=cost,
            location=location,
            operating_system=operating_system,
            cpu=cpu,
            ram=ram,
            storage=storage,
            is_active=status not in ['retired', 'lost', 'stolen']
        )
        assets.append(asset)
        
        if (i + 1) % 1000 == 0:
            print(f"  Created {i + 1} assets...")

    print("\n🎉 Stress test data creation completed!")
    print(f"📊 Final counts:")
    print(f"  - {BusinessUnit.objects.count()} business units")
    print(f"  - {Employee.objects.count()} employees")
    print(f"  - {Asset.objects.count()} assets")
    print(f"  - {Manufacturer.objects.count()} manufacturers")
    print(f"  - {AssetModel.objects.count()} asset models")
    print(f"  - {AssetType.objects.count()} asset types")
    print(f"  - {DeviceQuality.objects.count()} device qualities")
    
    # Print asset status distribution
    print(f"\n📈 Asset status distribution:")
    for status, _ in Asset.STATUS_CHOICES:
        count = Asset.objects.filter(status=status).count()
        percentage = (count / Asset.objects.count()) * 100
        print(f"  - {status}: {count} ({percentage:.1f}%)")
    
    # Print asset type distribution
    print(f"\n📱 Asset type distribution:")
    for asset_type in AssetType.objects.all():
        count = Asset.objects.filter(asset_model__asset_type=asset_type).count()
        percentage = (count / Asset.objects.count()) * 100
        print(f"  - {asset_type.label}: {count} ({percentage:.1f}%)")

if __name__ == '__main__':
    create_stress_test_data()
