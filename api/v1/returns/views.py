from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from returns.models import ReturnTemplate, ReturnChecklistItem, ReturnInstance, ReturnResult
from .serializers import ReturnTemplateSerializer, ReturnChecklistItemSerializer, ReturnInstanceSerializer, ReturnResultSerializer

class ReturnTemplateViewSet(viewsets.ModelViewSet):
    queryset = ReturnTemplate.objects.all()
    serializer_class = ReturnTemplateSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'asset_types']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_date']
    ordering = ['name']

class ReturnChecklistItemViewSet(viewsets.ModelViewSet):
    queryset = ReturnChecklistItem.objects.all()
    serializer_class = ReturnChecklistItemSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'return_template', 'is_required']
    search_fields = ['item_name', 'description']
    ordering_fields = ['display_order', 'item_name']
    ordering = ['display_order', 'item_name']

class ReturnInstanceViewSet(viewsets.ModelViewSet):
    queryset = ReturnInstance.objects.all()
    serializer_class = ReturnInstanceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['return_status', 'asset', 'return_template', 'returned_by', 'processed_by']
    search_fields = ['return_notes']
    ordering_fields = ['return_date', 'created_date']
    ordering = ['-return_date']

class ReturnResultViewSet(viewsets.ModelViewSet):
    queryset = ReturnResult.objects.all()
    serializer_class = ReturnResultSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'return_instance', 'checklist_item', 'processed_by']
    search_fields = ['notes']
    ordering_fields = ['process_date', 'created_date']
    ordering = ['process_date']
