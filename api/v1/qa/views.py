from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from qa.models import QATemplate, QAChecklistItem, QAInstance, QAResult
from .serializers import QATemplateSerializer, QAChecklistItemSerializer, QAInstanceSerializer, QAResultSerializer

class QATemplateViewSet(viewsets.ModelViewSet):
    queryset = QATemplate.objects.all()
    serializer_class = QATemplateSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'asset_type']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_date']
    ordering = ['name']

class QAChecklistItemViewSet(viewsets.ModelViewSet):
    queryset = QAChecklistItem.objects.all()
    serializer_class = QAChecklistItemSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'qa_template', 'is_required']
    search_fields = ['item_name', 'description']
    ordering_fields = ['display_order', 'item_name']
    ordering = ['display_order', 'item_name']

class QAInstanceViewSet(viewsets.ModelViewSet):
    queryset = QAInstance.objects.all()
    serializer_class = QAInstanceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['qa_status', 'asset', 'qa_template', 'qa_tested_by']
    search_fields = ['qa_notes']
    ordering_fields = ['qa_date', 'created_date']
    ordering = ['-qa_date']

class QAResultViewSet(viewsets.ModelViewSet):
    queryset = QAResult.objects.all()
    serializer_class = QAResultSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'qa_instance', 'checklist_item', 'tested_by']
    search_fields = ['notes']
    ordering_fields = ['test_date', 'created_date']
    ordering = ['test_date']
