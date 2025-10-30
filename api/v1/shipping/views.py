from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from shipping.models import ShippingHistory, ShippingStaging, ShippingBundle, ShippingLocation
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import (
    ShippingHistorySerializer,
    ShippingStagingSerializer,
    ShippingBundleSerializer,
    ShippingLocationSerializer,
)

class ShippingHistoryViewSet(viewsets.ModelViewSet):
    queryset = ShippingHistory.objects.all()
    serializer_class = ShippingHistorySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'asset', 'carrier']
    search_fields = ['tracking_number', 'recipient_name', 'recipient_email']
    ordering_fields = ['shipped_date', 'delivered_date', 'created_date']
    ordering = ['-shipped_date']

class ShippingStagingViewSet(viewsets.ModelViewSet):
    queryset = ShippingStaging.objects.all()
    serializer_class = ShippingStagingSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'asset', 'employee', 'staged_by']
    search_fields = ['recipient_name', 'recipient_email', 'notes']
    ordering_fields = ['staged_date', 'shipped_date', 'created_date']
    ordering = ['-staged_date']

    @action(detail=False, methods=['get'])
    def bundles(self, request):
        """Return normalized bundles via ShippingBundle model with nested items."""
        bundles = ShippingBundle.objects.prefetch_related('items').order_by('-created_date')
        serializer = ShippingBundleSerializer(bundles, many=True)
        return Response(serializer.data)

class ShippingBundleViewSet(viewsets.ModelViewSet):
    queryset = ShippingBundle.objects.all().order_by('-created_date')
    serializer_class = ShippingBundleSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'carrier']
    search_fields = ['tracking_number', 'notes']
    ordering_fields = ['created_date', 'shipped_date']
    ordering = ['-created_date']


class ShippingLocationViewSet(viewsets.ModelViewSet):
    queryset = ShippingLocation.objects.all().order_by('name')
    serializer_class = ShippingLocationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'country']
    search_fields = ['name', 'city', 'state', 'zip', 'country']
    ordering_fields = ['name', 'created_date']
    ordering = ['name']
