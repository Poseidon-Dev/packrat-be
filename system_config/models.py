from django.db import models
from django.utils import timezone
import uuid

class EntityDisplayConfig(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    entity_type = models.CharField(max_length=100)
    display_format = models.CharField(max_length=500)
    fallback_field = models.CharField(max_length=100, blank=True)
    example = models.CharField(max_length=500, blank=True)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['entity_type']
    
    def __str__(self):
        return f"{self.entity_type} - {self.display_format}"

class SearchableField(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    entity_type = models.CharField(max_length=100)
    field_name = models.CharField(max_length=100)
    field_label = models.CharField(max_length=200)
    is_indexed = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['entity_type', 'display_order']
    
    def __str__(self):
        return f"{self.entity_type}.{self.field_name}"