from django.db import models
from django.utils import timezone
import uuid
from simple_history.models import HistoricalRecords

class AuditTrail(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    entity_type = models.CharField(max_length=100)
    entity_id = models.CharField(max_length=50)
    action = models.CharField(max_length=100)
    timestamp = models.DateTimeField(default=timezone.now)
    user_id = models.CharField(max_length=50, blank=True)
    user_name = models.CharField(max_length=200, blank=True)
    details = models.TextField(blank=True)
    old_values = models.JSONField(default=dict, blank=True)
    new_values = models.JSONField(default=dict, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['entity_type', 'entity_id']),
            models.Index(fields=['user_id']),
            models.Index(fields=['timestamp']),
        ]
    
    def __str__(self):
        return f"Audit {self.id} - {self.action}"

class Alert(models.Model):
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('acknowledged', 'Acknowledged'),
        ('resolved', 'Resolved'),
        ('dismissed', 'Dismissed'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    title = models.CharField(max_length=200)
    message = models.TextField()
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    entity_type = models.CharField(max_length=100, blank=True)
    entity_id = models.CharField(max_length=50, blank=True)
    created_by = models.CharField(max_length=50, blank=True)
    acknowledged_by = models.CharField(max_length=50, blank=True)
    acknowledged_date = models.DateTimeField(null=True, blank=True)
    resolved_by = models.CharField(max_length=50, blank=True)
    resolved_date = models.DateTimeField(null=True, blank=True)
    resolution_notes = models.TextField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['-created_date']
    
    def __str__(self):
        return f"Alert {self.id} - {self.title}"