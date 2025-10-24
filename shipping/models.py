from django.db import models
from django.utils import timezone
import uuid

class ShippingHistory(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('shipped', 'Shipped'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
        ('returned', 'Returned'),
        ('lost', 'Lost'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    asset = models.ForeignKey('assets.Asset', on_delete=models.CASCADE, related_name='shipping_history')
    shipped_date = models.DateTimeField(default=timezone.now)
    tracking_number = models.CharField(max_length=100, blank=True)
    carrier = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    delivered_date = models.DateTimeField(null=True, blank=True)
    recipient_name = models.CharField(max_length=200, blank=True)
    recipient_email = models.EmailField(blank=True)
    
    # Shipping address
    shipping_street = models.CharField(max_length=200, blank=True)
    shipping_city = models.CharField(max_length=100, blank=True)
    shipping_state = models.CharField(max_length=50, blank=True)
    shipping_zip = models.CharField(max_length=20, blank=True)
    shipping_country = models.CharField(max_length=50, default='USA')
    
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    insurance_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-shipped_date']
    
    def __str__(self):
        return f"Ship {self.id} - {self.asset}"

class ShippingStaging(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('ready', 'Ready'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    asset = models.ForeignKey('assets.Asset', on_delete=models.CASCADE, related_name='shipping_staging')
    employee = models.ForeignKey('employees.Employee', on_delete=models.CASCADE, null=True, blank=True, related_name='shipping_staging')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    recipient_name = models.CharField(max_length=200, blank=True)
    recipient_email = models.EmailField(blank=True)
    
    # Shipping address
    shipping_street = models.CharField(max_length=200, blank=True)
    shipping_city = models.CharField(max_length=100, blank=True)
    shipping_state = models.CharField(max_length=50, blank=True)
    shipping_zip = models.CharField(max_length=20, blank=True)
    shipping_country = models.CharField(max_length=50, default='USA')
    
    carrier = models.CharField(max_length=100, blank=True)
    service_type = models.CharField(max_length=100, blank=True)
    insurance_required = models.BooleanField(default=False)
    signature_required = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    staged_by = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='staged_shipping')
    staged_date = models.DateTimeField(default=timezone.now)
    shipped_date = models.DateTimeField(null=True, blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-staged_date']
    
    def __str__(self):
        return f"Shipping {self.id} - {self.asset}"