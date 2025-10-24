from rest_framework import serializers
from business_units.models import BusinessUnit

class BusinessUnitSerializer(serializers.ModelSerializer):
    manager_name = serializers.CharField(source='manager.first_name', read_only=True)
    manager_last_name = serializers.CharField(source='manager.last_name', read_only=True)
    parent_unit_name = serializers.CharField(source='parent_unit.name', read_only=True)
    
    class Meta:
        model = BusinessUnit
        fields = '__all__'
