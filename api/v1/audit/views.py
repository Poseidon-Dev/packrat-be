from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from audit.models import AuditTrail, Alert
from .serializers import AuditTrailSerializer, AlertSerializer

class AuditTrailViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditTrail.objects.all()
    serializer_class = AuditTrailSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['entity_type', 'entity_id', 'action', 'user_id']
    search_fields = ['details', 'user_name']
    ordering_fields = ['timestamp', 'created_date']
    ordering = ['-timestamp']

class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['severity', 'status', 'entity_type', 'entity_id', 'created_by']
    search_fields = ['title', 'message', 'resolution_notes']
    ordering_fields = ['created_date', 'acknowledged_date', 'resolved_date']
    ordering = ['-created_date']
