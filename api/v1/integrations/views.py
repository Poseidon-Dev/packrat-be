from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from integrations.models import Integration, EntityRelationship
from .serializers import IntegrationSerializer, EntityRelationshipSerializer

class IntegrationViewSet(viewsets.ModelViewSet):
    queryset = Integration.objects.all()
    serializer_class = IntegrationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'type', 'authentication_type', 'sync_status']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_date', 'last_sync']
    ordering = ['name']

class EntityRelationshipViewSet(viewsets.ModelViewSet):
    queryset = EntityRelationship.objects.all()
    serializer_class = EntityRelationshipSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'source_entity_type', 'target_entity_type', 'relationship_type']
    search_fields = ['description']
    ordering_fields = ['created_date']
    ordering = ['source_entity_type', 'source_entity_id']
