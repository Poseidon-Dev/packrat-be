from django.db import models
from django.utils import timezone
import uuid
from simple_history.models import HistoricalRecords

class QATemplate(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    asset_types = models.ManyToManyField('assets.AssetType', related_name='qa_templates')
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['name']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"qa-template-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name

class QAChecklistItem(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    qa_template = models.ForeignKey(QATemplate, on_delete=models.CASCADE, related_name='checklist_items')
    item_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_required = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['display_order', 'item_name']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"qa-item-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.item_name

class QAInstance(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    asset = models.ForeignKey('assets.Asset', on_delete=models.CASCADE, related_name='qa_instances')
    qa_template = models.ForeignKey(QATemplate, on_delete=models.CASCADE, related_name='instances')
    qa_date = models.DateTimeField(default=timezone.now)
    qa_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    qa_tested_by = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='qa_tests')
    qa_notes = models.TextField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['-qa_date']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"qa-instance-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"QA {self.id} - {self.asset}"

class QAResult(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
        ('skipped', 'Skipped'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    qa_instance = models.ForeignKey(QAInstance, on_delete=models.CASCADE, related_name='results')
    checklist_item = models.ForeignKey(QAChecklistItem, on_delete=models.CASCADE, related_name='results')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    tested_by = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='qa_item_tests')
    test_date = models.DateTimeField(default=timezone.now)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['test_date']
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = f"qa-result-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.qa_instance} - {self.checklist_item.item_name}"