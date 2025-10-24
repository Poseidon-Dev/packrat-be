from rest_framework import viewsets
from employees.models import Employee, EmployeeStatus
from .serializers import EmployeeSerializer, EmployeeStatusSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    filterset_fields = ['status', 'business_unit', 'is_active']
    search_fields = ['first_name', 'last_name', 'email', 'employee_id']
    ordering_fields = ['first_name', 'last_name', 'created_date', 'updated_date']
    ordering = ['last_name', 'first_name']

class EmployeeStatusViewSet(viewsets.ModelViewSet):
    queryset = EmployeeStatus.objects.all()
    serializer_class = EmployeeStatusSerializer
    filterset_fields = ['is_active']
    search_fields = ['label', 'value']
    ordering_fields = ['display_order', 'label']
    ordering = ['display_order', 'label']
