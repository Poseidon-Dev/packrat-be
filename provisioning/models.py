from django.db import models
from django.utils import timezone
import uuid

class ProvisioningStaging(models.Model):
    STATUS_CHOICES = [
        ('staged', 'Staged'),
        ('ready', 'Ready'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    STAGING_TYPE_CHOICES = [
        ('provisioning', 'Provisioning'),
        ('return', 'Return'),
        ('repair', 'Repair'),
        ('retirement', 'Retirement'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    asset = models.ForeignKey('assets.Asset', on_delete=models.CASCADE, related_name='staging_items')
    employee = models.ForeignKey('employees.Employee', on_delete=models.CASCADE, null=True, blank=True, related_name='staging_items')
    staging_type = models.CharField(max_length=20, choices=STAGING_TYPE_CHOICES, default='provisioning')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='staged')
    staged_by = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='staged_items')
    staged_date = models.DateTimeField(default=timezone.now)
    provisioned_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-staged_date']
    
    def __str__(self):
        return f"Staging {self.id} - {self.asset}"

class TechnicianWorkItem(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    asset = models.ForeignKey('assets.Asset', on_delete=models.CASCADE, null=True, blank=True, related_name='work_items')
    employee = models.ForeignKey('employees.Employee', on_delete=models.CASCADE, null=True, blank=True, related_name='work_items')
    assigned_to = models.ForeignKey('employees.Employee', on_delete=models.CASCADE, related_name='assigned_work_items')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    due_date = models.DateTimeField(null=True, blank=True)
    completed_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_date']
    
    def __str__(self):
        return f"{self.title} - {self.assigned_to}"