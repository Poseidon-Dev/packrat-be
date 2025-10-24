from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from manufacturers.models import Manufacturer, DeviceQuality
from .serializers import ManufacturerSerializer, DeviceQualitySerializer

class ManufacturerViewSet(viewsets.ModelViewSet):
    queryset = Manufacturer.objects.all()
    serializer_class = ManufacturerSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active']
    search_fields = ['name', 'code', 'description']
    ordering_fields = ['name', 'created_date']
    ordering = ['name']

class DeviceQualityViewSet(viewsets.ModelViewSet):
    queryset = DeviceQuality.objects.all()
    serializer_class = DeviceQualitySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active']
    search_fields = ['label', 'value']
    ordering_fields = ['display_order', 'label']
    ordering = ['display_order', 'label']
