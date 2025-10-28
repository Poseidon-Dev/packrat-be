from django.db import models
from django.utils import timezone
import uuid
from simple_history.models import HistoricalRecords

class Employee(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    employee_id = models.CharField(max_length=50, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    employee_status = models.ForeignKey('EmployeeStatus', on_delete=models.PROTECT, null=True, blank=True, related_name='employees')
    business_unit = models.ForeignKey('business_units.BusinessUnit', on_delete=models.CASCADE, related_name='employees')
    department = models.CharField(max_length=200, blank=True)
    position = models.CharField(max_length=200, blank=True)
    manager = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='direct_reports')
    hire_date = models.DateTimeField(default=timezone.now)
    termination_date = models.DateTimeField(null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    mobile = models.CharField(max_length=20, blank=True)
    work_location = models.CharField(max_length=100, blank=True)
    office_location = models.CharField(max_length=200, blank=True)
    badge_id = models.CharField(max_length=50, blank=True)
    access_level = models.CharField(max_length=50, default='Standard')
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class EmployeeStatus(models.Model):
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