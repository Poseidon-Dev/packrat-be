from rest_framework import serializers
from system_config.models import EntityDisplayConfig, SearchableField

class EntityDisplayConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = EntityDisplayConfig
        fields = '__all__'

class SearchableFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = SearchableField
        fields = '__all__'
