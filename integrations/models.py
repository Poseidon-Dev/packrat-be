from django.db import models
from django.utils import timezone
import uuid

class Integration(models.Model):
    INTEGRATION_TYPES = [
        ('directory_service', 'Directory Service'),
        ('hr_system', 'HR System'),
        ('asset_management', 'Asset Management'),
        ('ticketing', 'Ticketing System'),
        ('email', 'Email System'),
        ('other', 'Other'),
    ]
    
    AUTHENTICATION_TYPES = [
        ('oauth2', 'OAuth 2.0'),
        ('basic', 'Basic Auth'),
        ('api_key', 'API Key'),
        ('certificate', 'Certificate'),
        ('saml', 'SAML'),
        ('other', 'Other'),
    ]
    
    SYNC_STATUS_CHOICES = [
        ('success', 'Success'),
        ('error', 'Error'),
        ('in_progress', 'In Progress'),
        ('pending', 'Pending'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=50, choices=INTEGRATION_TYPES)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    endpoint_url = models.URLField(blank=True)
    authentication_type = models.CharField(max_length=50, choices=AUTHENTICATION_TYPES, default='oauth2')
    credentials = models.JSONField(default=dict, blank=True)
    sync_frequency_minutes = models.IntegerField(default=60)
    last_sync = models.DateTimeField(null=True, blank=True)
    sync_status = models.CharField(max_length=20, choices=SYNC_STATUS_CHOICES, default='pending')
    sync_error_message = models.TextField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name

class EntityRelationship(models.Model):
    RELATIONSHIP_TYPES = [
        ('parent_child', 'Parent-Child'),
        ('sibling', 'Sibling'),
        ('dependency', 'Dependency'),
        ('reference', 'Reference'),
        ('other', 'Other'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    source_entity_type = models.CharField(max_length=100)
    source_entity_id = models.CharField(max_length=50)
    target_entity_type = models.CharField(max_length=100)
    target_entity_id = models.CharField(max_length=50)
    relationship_type = models.CharField(max_length=50, choices=RELATIONSHIP_TYPES)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['source_entity_type', 'source_entity_id']
        indexes = [
            models.Index(fields=['source_entity_type', 'source_entity_id']),
            models.Index(fields=['target_entity_type', 'target_entity_id']),
        ]
    
    def __str__(self):
        return f"{self.source_entity_type}:{self.source_entity_id} -> {self.target_entity_type}:{self.target_entity_id}"