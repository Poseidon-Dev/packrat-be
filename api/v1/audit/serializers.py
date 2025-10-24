from rest_framework import serializers
from audit.models import AuditTrail


class AuditTrailSerializer(serializers.ModelSerializer):
    """
    Serializer for audit trail entries
    """
    class Meta:
        model = AuditTrail
        fields = '__all__'