from rest_framework import serializers
from employees.models import Employee, EmployeeStatus

class EmployeeStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeStatus
        fields = '__all__'

class EmployeeStatusWithCountSerializer(serializers.ModelSerializer):
    employee_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = EmployeeStatus
        fields = '__all__'

class EmployeeSerializer(serializers.ModelSerializer):
    business_unit_name = serializers.CharField(source='business_unit.name', read_only=True)
    manager_name = serializers.CharField(source='manager.first_name', read_only=True)
    manager_last_name = serializers.CharField(source='manager.last_name', read_only=True)
    full_name = serializers.SerializerMethodField()
    status = serializers.CharField(source='employee_status.value', read_only=True)
    status_label = serializers.CharField(source='employee_status.label', read_only=True)
    
    class Meta:
        model = Employee
        fields = '__all__'
    
    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
