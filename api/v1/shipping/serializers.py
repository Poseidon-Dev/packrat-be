from rest_framework import serializers
from shipping.models import ShippingHistory, ShippingStaging

class ShippingHistorySerializer(serializers.ModelSerializer):
    asset_name = serializers.CharField(source='asset.name', read_only=True)
    asset_tag = serializers.CharField(source='asset.asset_tag', read_only=True)
    
    class Meta:
        model = ShippingHistory
        fields = '__all__'

class ShippingStagingSerializer(serializers.ModelSerializer):
    asset_name = serializers.CharField(source='asset.name', read_only=True)
    asset_tag = serializers.CharField(source='asset.asset_tag', read_only=True)
    employee_name = serializers.CharField(source='employee.first_name', read_only=True)
    employee_last_name = serializers.CharField(source='employee.last_name', read_only=True)
    staged_by_name = serializers.CharField(source='staged_by.first_name', read_only=True)
    staged_by_last_name = serializers.CharField(source='staged_by.last_name', read_only=True)
    
    class Meta:
        model = ShippingStaging
        fields = '__all__'
