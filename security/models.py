from django.db import models
from django.utils import timezone
import uuid

class Role(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    permissions = models.JSONField(default=list, blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name

class UserRole(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    user_id = models.CharField(max_length=50)
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='user_assignments')
    assigned_by = models.CharField(max_length=50, blank=True)
    assigned_date = models.DateTimeField(default=timezone.now)
    expires_date = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-assigned_date']
        indexes = [
            models.Index(fields=['user_id']),
            models.Index(fields=['role']),
        ]
    
    def __str__(self):
        return f"{self.user_id} - {self.role.name}"

class UserSettings(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    user_id = models.CharField(max_length=50, unique=True)
    preferences = models.JSONField(default=dict, blank=True)
    theme = models.CharField(max_length=50, default='light')
    language = models.CharField(max_length=10, default='en')
    time_zone = models.CharField(max_length=50, default='UTC')
    notifications = models.JSONField(default=dict, blank=True)
    dashboard_config = models.JSONField(default=dict, blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['user_id']
    
    def __str__(self):
        return f"Settings for {self.user_id}"