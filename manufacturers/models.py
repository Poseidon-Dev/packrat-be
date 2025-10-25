from django.db import models
from django.utils import timezone
import uuid
from simple_history.models import HistoricalRecords

class Manufacturer(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    website = models.URLField(blank=True)
    
    # Contact information
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    street = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=50, blank=True)
    zip_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=50, default='USA')
    
    # Vendor information
    vendor_id = models.CharField(max_length=50, blank=True)
    account_manager = models.CharField(max_length=200, blank=True)
    account_manager_email = models.EmailField(blank=True)
    account_manager_phone = models.CharField(max_length=20, blank=True)
    support_email = models.EmailField(blank=True)
    support_phone = models.CharField(max_length=20, blank=True)
    warranty_contact = models.EmailField(blank=True)
    
    # Business terms
    payment_terms = models.CharField(max_length=100, blank=True)
    shipping_terms = models.CharField(max_length=100, blank=True)
    currency = models.CharField(max_length=3, default='USD')
    tax_id = models.CharField(max_length=50, blank=True)
    duns_number = models.CharField(max_length=50, blank=True)
    certifications = models.JSONField(default=list, blank=True)
    
    # Product categories
    product_categories = models.JSONField(default=list, blank=True)
    
    # Support information
    technical_support_phone = models.CharField(max_length=20, blank=True)
    technical_support_email = models.EmailField(blank=True)
    technical_support_hours = models.CharField(max_length=100, blank=True)
    technical_support_languages = models.JSONField(default=list, blank=True)
    business_support_phone = models.CharField(max_length=20, blank=True)
    business_support_email = models.EmailField(blank=True)
    business_support_hours = models.CharField(max_length=100, blank=True)
    dedicated_support = models.BooleanField(default=False)
    
    # Repair services
    authorized_service_providers = models.BooleanField(default=False)
    mail_in_repair = models.BooleanField(default=False)
    on_site_repair = models.BooleanField(default=False)
    turnaround_days = models.IntegerField(null=True, blank=True)
    
    # Integration data
    vendor_portal_url = models.URLField(blank=True)
    api_available = models.BooleanField(default=False)
    api_version = models.CharField(max_length=20, blank=True)
    api_authentication = models.CharField(max_length=50, blank=True)
    catalog_id = models.CharField(max_length=50, blank=True)
    last_sync = models.DateTimeField(null=True, blank=True)
    
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name

class DeviceQuality(models.Model):
    COLOR_CHOICES = [
        ('emerald', 'Emerald'),
        ('blue', 'Blue'),
        ('green', 'Green'),
        ('yellow', 'Yellow'),
        ('orange', 'Orange'),
        ('purple', 'Purple'),
        ('red', 'Red'),
        ('gray', 'Gray'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    value = models.CharField(max_length=100, unique=True)
    label = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    color = models.CharField(max_length=20, choices=COLOR_CHOICES, default='gray')
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['display_order', 'label']
    
    def __str__(self):
        return self.label