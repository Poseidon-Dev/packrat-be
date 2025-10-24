from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from shipping.models import ShippingHistory, ShippingStaging
from .serializers import ShippingHistorySerializer, ShippingStagingSerializer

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
