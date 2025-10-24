from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from business_units.models import BusinessUnit
from .serializers import BusinessUnitSerializer

class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = BusinessUnitSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'level']
    search_fields = ['name', 'code', 'description']
    ordering_fields = ['name', 'level', 'created_date']
    ordering = ['name']
