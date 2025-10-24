from rest_framework import serializers
from manufacturers.models import Manufacturer, DeviceQuality

class DeviceQualitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DeviceQuality
        fields = '__all__'

class ManufacturerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manufacturer
        fields = '__all__'
