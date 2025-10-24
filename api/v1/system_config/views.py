from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from system_config.models import EntityDisplayConfig, SearchableField
from .serializers import EntityDisplayConfigSerializer, SearchableFieldSerializer

class EntityDisplayConfigViewSet(viewsets.ModelViewSet):
    queryset = EntityDisplayConfig.objects.all()
    serializer_class = EntityDisplayConfigSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'entity_type']
    search_fields = ['entity_type', 'display_format', 'example']
    ordering_fields = ['entity_type', 'created_date']
    ordering = ['entity_type']

class SearchableFieldViewSet(viewsets.ModelViewSet):
    queryset = SearchableField.objects.all()
    serializer_class = SearchableFieldSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'entity_type', 'is_indexed']
    search_fields = ['entity_type', 'field_name', 'field_label']
    ordering_fields = ['entity_type', 'display_order', 'field_name']
    ordering = ['entity_type', 'display_order']
