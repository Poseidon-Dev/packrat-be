from rest_framework import serializers
from shipping.models import ShippingHistory, ShippingStaging, ShippingBundle, ShippingLocation
from assets.models import Asset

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
    # Minimal embedded asset details for FE rendering without extra calls
    class AssetMiniSerializer(serializers.ModelSerializer):
        model_name = serializers.CharField(source='asset_model.name', read_only=True)
        asset_type_label = serializers.CharField(source='asset_model.asset_type.label', read_only=True)

        class Meta:
            model = Asset
            fields = ['id', 'serial_number', 'asset_tag', 'model_name', 'asset_type_label']

    asset_detail = AssetMiniSerializer(source='asset', read_only=True)
    
    class Meta:
        model = ShippingStaging
        fields = '__all__'


class ShippingBundleSerializer(serializers.ModelSerializer):
    items = ShippingStagingSerializer(many=True, read_only=True)

    class Meta:
        model = ShippingBundle
        fields = '__all__'
        extra_kwargs = {
            'id': {'required': False, 'allow_blank': True}
        }

    def create(self, validated_data):
        # Let model.save() generate id
        instance = ShippingBundle(**validated_data)
        instance.save()
        return instance


class ShippingLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShippingLocation
        fields = '__all__'
