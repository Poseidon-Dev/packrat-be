from rest_framework import serializers
from integrations.models import Integration, EntityRelationship

class IntegrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Integration
        fields = '__all__'

class EntityRelationshipSerializer(serializers.ModelSerializer):
    class Meta:
        model = EntityRelationship
        fields = '__all__'
