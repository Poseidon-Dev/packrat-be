from django.db import models
from django.utils import timezone
import uuid
from simple_history.models import HistoricalRecords

# Create your models here.

class AssetType(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    value = models.CharField(max_length=100, unique=True)
    label = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    is_accessory = models.BooleanField(default=False)
    internal_eol_duration = models.IntegerField(null=True, blank=True, help_text="End of life duration in months")
    external_eol_date = models.DateField(null=True, blank=True)
    post_return_status = models.CharField(max_length=50, default='in_stock')
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['display_order', 'label']
    
    def __str__(self):
        return self.label

class AssetTypeGroup(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    group_name = models.CharField(max_length=200)
    asset_type = models.ForeignKey(AssetType, on_delete=models.CASCADE, related_name='groups')
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['display_order', 'group_name']
    
    def __str__(self):
        return self.group_name

class AssetStatus(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    value = models.CharField(max_length=100, unique=True)
    label = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    color = models.CharField(max_length=20, default='gray')
    is_final_status = models.BooleanField(default=False)
    requires_approval = models.BooleanField(default=False)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['display_order', 'label']
    
    def __str__(self):
        return self.label

class AssetStatusGrouping(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    group_name = models.CharField(max_length=200)
    asset_status = models.ForeignKey(AssetStatus, on_delete=models.CASCADE, related_name='groupings')
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['display_order', 'group_name']
    
    def __str__(self):
        return self.group_name

class AssetModel(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=300)
    manufacturer = models.ForeignKey('manufacturers.Manufacturer', on_delete=models.CASCADE, related_name='asset_models')
    asset_type = models.ForeignKey(AssetType, on_delete=models.CASCADE, related_name='models')
    model_number = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    specifications = models.JSONField(default=dict, blank=True)
    pricing = models.JSONField(default=dict, blank=True)
    warranty_duration_months = models.IntegerField(null=True, blank=True)
    eol_date = models.DateField(null=True, blank=True)
    support_end_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name

class AccessoryType(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    value = models.CharField(max_length=100, unique=True)
    label = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['display_order', 'label']
    
    def __str__(self):
        return self.label

class AccessoryGrouping(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    asset = models.ForeignKey('Asset', on_delete=models.CASCADE, related_name='accessory_groupings', null=True, blank=True)
    accessory_type = models.ForeignKey(AccessoryType, on_delete=models.CASCADE, related_name='groupings')
    quantity = models.IntegerField(default=1)
    assigned_date = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=50, default='active')
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['-assigned_date']
    
    def __str__(self):
        return f"{self.asset} - {self.accessory_type.label}"

class Asset(models.Model):
    STATUS_CHOICES = [
        ('in_stock', 'In Stock'),
        ('deployed', 'Deployed'),
        ('in_repair', 'In Repair'),
        ('pending_qa', 'Pending QA'),
        ('ready_for_shipment', 'Ready for Shipment'),
        ('retired', 'Retired'),
        ('lost', 'Lost'),
        ('stolen', 'Stolen'),
        ('in_staging', 'In Staging'),
        ('awaiting_qa', 'Awaiting QA'),
        ('in_qa', 'In QA'),
        ('awaiting_shipping', 'Awaiting Shipping'),
        ('in_shipping', 'In Shipping'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=300)
    asset_tag = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='in_stock')
    manufacturer = models.ForeignKey('manufacturers.Manufacturer', on_delete=models.CASCADE, related_name='assets', null=True, blank=True)
    asset_model = models.ForeignKey(AssetModel, on_delete=models.CASCADE, related_name='assets', null=True, blank=True)
    business_unit = models.ForeignKey('business_units.BusinessUnit', on_delete=models.CASCADE, related_name='assets', null=True, blank=True)
    device_quality = models.ForeignKey('manufacturers.DeviceQuality', on_delete=models.CASCADE, related_name='assets', null=True, blank=True)
    serial_number = models.CharField(max_length=100, blank=True)
    assigned_to = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_assets')
    user_upn = models.EmailField(blank=True)
    purchase_date = models.DateTimeField(null=True, blank=True)
    end_of_life_date = models.DateTimeField(null=True, blank=True)
    warranty_end_date = models.DateTimeField(null=True, blank=True)
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    location = models.CharField(max_length=200, null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    
    # Technical specifications
    mac_address = models.CharField(max_length=17, null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    operating_system = models.CharField(max_length=100, null=True, blank=True)
    cpu = models.CharField(max_length=100, null=True, blank=True)
    ram = models.CharField(max_length=100, null=True, blank=True)
    storage = models.CharField(max_length=100, null=True, blank=True)
    screen_size = models.CharField(max_length=20, null=True, blank=True)
    resolution = models.CharField(max_length=20, null=True, blank=True)
    graphics_card = models.CharField(max_length=100, null=True, blank=True)
    battery_health = models.CharField(max_length=20, null=True, blank=True)
    wifi_card = models.CharField(max_length=100, null=True, blank=True)
    bluetooth_version = models.CharField(max_length=20, null=True, blank=True)
    usb_ports = models.CharField(max_length=200, null=True, blank=True)
    hdmi_ports = models.CharField(max_length=100, null=True, blank=True)
    ethernet_port = models.CharField(max_length=100, null=True, blank=True)
    webcam = models.CharField(max_length=100, null=True, blank=True)
    microphone = models.CharField(max_length=100, null=True, blank=True)
    speakers = models.CharField(max_length=100, null=True, blank=True)
    trackpad = models.CharField(max_length=100, null=True, blank=True)
    keyboard = models.CharField(max_length=100, null=True, blank=True)
    external_monitors = models.IntegerField(null=True, blank=True)
    dock_station = models.CharField(max_length=100, null=True, blank=True)
    software_installed = models.JSONField(default=list, blank=True)
    
    # Security status
    encryption_enabled = models.BooleanField(default=False)
    firewall_enabled = models.BooleanField(default=False)
    antivirus_installed = models.BooleanField(default=False)
    last_security_scan = models.DateTimeField(null=True, blank=True)
    compliance_status = models.CharField(max_length=50, default='unknown')
    
    # Integration data
    mdm_enrolled = models.BooleanField(default=False)
    mdm_system = models.CharField(max_length=100, null=True, blank=True)
    ad_joined = models.BooleanField(default=False)
    azure_ad_joined = models.BooleanField(default=False)
    intune_enrolled = models.BooleanField(default=False)
    
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['asset_tag']
    
    def __str__(self):
        return f"{self.asset_tag} - {self.name}"
