from django.db import models
from django.utils import timezone
import uuid

class ReturnTemplate(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    asset_types = models.ManyToManyField('assets.AssetType', related_name='return_templates')
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"ret-template-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name

class ReturnChecklistItem(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    return_template = models.ForeignKey(ReturnTemplate, on_delete=models.CASCADE, related_name='checklist_items')
    item_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_required = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['display_order', 'item_name']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"ret-item-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.item_name

class ReturnInstance(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    asset = models.ForeignKey('assets.Asset', on_delete=models.CASCADE, related_name='return_instances')
    return_template = models.ForeignKey(ReturnTemplate, on_delete=models.CASCADE, related_name='instances')
    return_date = models.DateTimeField(default=timezone.now)
    return_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    returned_by = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='returned_assets')
    processed_by = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='processed_returns')
    return_notes = models.TextField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-return_date']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"ret-instance-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Return {self.id} - {self.asset}"

class ReturnResult(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('skipped', 'Skipped'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    return_instance = models.ForeignKey(ReturnInstance, on_delete=models.CASCADE, related_name='results')
    checklist_item = models.ForeignKey(ReturnChecklistItem, on_delete=models.CASCADE, related_name='results')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    processed_by = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='return_item_processing')
    process_date = models.DateTimeField(default=timezone.now)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['process_date']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"ret-result-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.return_instance} - {self.checklist_item.item_name}"