from django.db import models
from django.utils import timezone
import uuid
from simple_history.models import HistoricalRecords

class BusinessUnit(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    parent_unit = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='sub_units')
    level = models.IntegerField(default=1)
    path = models.CharField(max_length=500, blank=True)
    manager = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_units')
    
    # Location information
    office = models.CharField(max_length=200, blank=True)
    floor = models.CharField(max_length=50, blank=True)
    street = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=50, blank=True)
    zip_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=50, default='USA')
    
    # Contact information
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    slack_channel = models.CharField(max_length=100, blank=True)
    
    # Budget information
    annual_budget = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    currency = models.CharField(max_length=3, default='USD')
    fiscal_year = models.CharField(max_length=10, blank=True)
    budget_allocated = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    budget_remaining = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    # Statistics
    employee_count = models.IntegerField(default=0)
    asset_count = models.IntegerField(default=0)
    asset_value = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    # Access control
    building_access = models.JSONField(default=list, blank=True)
    system_access = models.JSONField(default=list, blank=True)
    data_classification = models.CharField(max_length=50, default='Internal')
    security_requirements = models.JSONField(default=list, blank=True)
    
    # Compliance
    data_retention_policy = models.CharField(max_length=100, blank=True)
    audit_requirements = models.JSONField(default=list, blank=True)
    last_audit_date = models.DateTimeField(null=True, blank=True)
    next_audit_date = models.DateTimeField(null=True, blank=True)
    compliance_status = models.CharField(max_length=50, default='compliant')
    
    # Integration data
    active_directory_ou = models.CharField(max_length=200, blank=True)
    ad_group_name = models.CharField(max_length=200, blank=True)
    ad_group_description = models.TextField(blank=True)
    hr_cost_center = models.CharField(max_length=50, blank=True)
    hr_profit_center = models.CharField(max_length=50, blank=True)
    hr_department_code = models.CharField(max_length=50, blank=True)
    financial_gl_account = models.CharField(max_length=50, blank=True)
    financial_budget_code = models.CharField(max_length=50, blank=True)
    
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    
    history = HistoricalRecords()
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name