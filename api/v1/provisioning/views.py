from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from provisioning.models import ProvisioningStaging, TechnicianWorkItem
from .serializers import ProvisioningStagingSerializer, TechnicianWorkItemSerializer

class ProvisioningStagingViewSet(viewsets.ModelViewSet):
    queryset = ProvisioningStaging.objects.all()
    serializer_class = ProvisioningStagingSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'staging_type', 'asset', 'employee', 'staged_by']
    search_fields = ['notes']
    ordering_fields = ['staged_date', 'created_date']
    ordering = ['-staged_date']

class TechnicianWorkItemViewSet(viewsets.ModelViewSet):
    queryset = TechnicianWorkItem.objects.all()
    serializer_class = TechnicianWorkItemSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'priority', 'asset', 'employee', 'assigned_to']
    search_fields = ['title', 'description', 'notes']
    ordering_fields = ['due_date', 'created_date', 'completed_date']
    ordering = ['-created_date']
