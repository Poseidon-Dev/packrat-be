from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend, FilterSet, CharFilter
from django.db.models.functions import Coalesce
from django.db.models import Count, Subquery, OuterRef, IntegerField, Q
from assets.models import Asset, AssetType, AssetTypeGroup, AssetStatus, AssetStatusGrouping, AssetModel, AccessoryType, AccessoryGrouping
from .serializers import (
    AssetSerializer, AssetTypeSerializer, AssetTypeGroupSerializer, 
    AssetStatusSerializer, AssetStatusGroupingSerializer, AssetModelSerializer,
    AccessoryTypeSerializer, AccessoryGroupingSerializer,
    AssetTypeWithCountSerializer, AssetStatusWithCountSerializer, AssetModelWithCountSerializer
)

class CustomPageNumberPagination(PageNumberPagination):
    page_size = 100  # Default page size
    page_size_query_param = 'page_size'  # Allow client to override page size
    max_page_size = 1000  # Maximum page size allowed

class AssetFilterSet(FilterSet):
    status = CharFilter(field_name='status', lookup_expr='iexact')
    asset_model__asset_type__value = CharFilter(field_name='asset_model__asset_type__value', lookup_expr='iexact')
    
    class Meta:
        model = Asset
        fields = ['status', 'business_unit', 'assigned_to', 'manufacturer', 'asset_model', 'asset_model__asset_type__value']

class AssetViewSet(viewsets.ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer
    filterset_class = AssetFilterSet
    filter_backends = [DjangoFilterBackend]
    pagination_class = CustomPageNumberPagination
    search_fields = ['name', 'asset_tag', 'serial_number']
    ordering_fields = ['created_date', 'updated_date', 'name', 'asset_tag']
    ordering = ['-created_date']

    @action(detail=False, methods=['get'])
    def types_with_counts(self, request):
        """Get all asset types with their counts"""
        types_with_counts = AssetType.objects.filter(is_active=True).annotate(
            asset_count=Count('assetmodel__asset', distinct=True)
        ).order_by('display_order', 'label')
        
        serializer = AssetTypeSerializer(types_with_counts, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def statuses_with_counts(self, request):
        """Get all asset statuses with their counts"""
        statuses_with_counts = AssetStatus.objects.filter(is_active=True).annotate(
            asset_count=Count('asset', distinct=True)
        ).order_by('display_order', 'label')
        
        serializer = AssetStatusSerializer(statuses_with_counts, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='dashboard_data', url_name='dashboard_data')
    def dashboard_data(self, request):
        """
        Dashboard payload with optional filtering:
        - asset_types: active AssetTypes with count of ACTIVE Assets per type (no zeroes)
        - asset_statuses: active AssetStatuses with count of ACTIVE Assets per status (no zeroes)
        - asset_models: active AssetModels with count of ACTIVE Assets per model (no zeroes)
        
        Query parameters:
        - asset_status: filter by asset status
        - asset_type: filter by asset type
        - asset_model: filter by asset model
        """
        
        # Get filter parameters
        asset_status = request.query_params.get('asset_status')
        asset_type = request.query_params.get('asset_type')
        asset_model = request.query_params.get('asset_model')
        business_unit = request.query_params.get('business_unit')
        
        # Build base asset filter (case-insensitive)
        asset_filter = Q(is_active=True)
        if asset_status:
            asset_filter &= Q(status__iexact=asset_status)
        if asset_type:
            asset_filter &= Q(asset_model__asset_type__value__iexact=asset_type)
        if asset_model:
            asset_filter &= Q(asset_model=asset_model)
        if business_unit:
            asset_filter &= Q(business_unit=business_unit)

        # --- Asset Types with counts (via AssetModel -> Asset) ---
        # Build type-specific filter (exclude asset_model filter since we're on AssetType)
        type_filter = Q(is_active=True)
        if asset_status:
            type_filter &= Q(models__assets__status__iexact=asset_status)
        if asset_type:
            type_filter &= Q(value__iexact=asset_type)  # Filter by the type itself (case-insensitive)
        if asset_model:
            type_filter &= Q(models__id=asset_model)
        if business_unit:
            type_filter &= Q(models__assets__business_unit=business_unit)
        
        types_with_counts = (
            AssetType.objects.filter(type_filter)
            .annotate(
                asset_count=Count(
                    'models__assets',
                    filter=Q(models__assets__is_active=True),
                    distinct=True,
                )
            )
            .filter(asset_count__gt=0)  # exclude zero-count types
            .order_by('display_order', 'label')
        )

        # --- Asset Statuses with counts (status value -> Asset.status) ---
        # Build status-specific filter for AssetStatus model (exclude status filter for status counts)
        status_filter = Q(is_active=True)
        # Note: We don't apply asset_status filter to status counts - we want to see all statuses
        # for the current type/model selection, not just the selected status
        
        # Build the subquery with proper asset filtering (exclude status filter)
        status_count_filter = Q(is_active=True)
        if asset_type:
            status_count_filter &= Q(asset_model__asset_type__value__iexact=asset_type)
        if asset_model:
            status_count_filter &= Q(asset_model=asset_model)
        if business_unit:
            status_count_filter &= Q(business_unit=business_unit)
        # Note: We intentionally exclude asset_status filter here
        
        asset_count_subq = (
            Asset.objects.filter(status_count_filter & Q(status=OuterRef('value')))
            .values('status')
            .annotate(c=Count('*'))
            .values('c')[:1]
        )
        statuses_with_counts = (
            AssetStatus.objects.filter(status_filter)
            .annotate(
                asset_count=Coalesce(Subquery(asset_count_subq, output_field=IntegerField()), 0)
            )
            .filter(asset_count__gt=0)  # exclude zero-count statuses
            .order_by('display_order', 'label')
        )

        # --- Asset Models with counts (direct reverse FK to Asset) ---
        # Build model-specific filter
        model_filter = Q(is_active=True)
        if asset_status:
            model_filter &= Q(assets__status__iexact=asset_status)
        if asset_type:
            model_filter &= Q(asset_type__value__iexact=asset_type)
        if asset_model:
            model_filter &= Q(id=asset_model)  # Filter by the model itself
        if business_unit:
            model_filter &= Q(assets__business_unit=business_unit)
            
        models_with_counts = (
            AssetModel.objects.filter(model_filter)
            .annotate(
                asset_count=Count('assets', filter=Q(assets__is_active=True), distinct=True)
            )
            .filter(asset_count__gt=0)  # exclude zero-count models
            .order_by('name')
        )

        return Response({
            'asset_types': AssetTypeWithCountSerializer(types_with_counts, many=True).data,
            'asset_statuses': AssetStatusWithCountSerializer(statuses_with_counts, many=True).data,
            'asset_models': AssetModelWithCountSerializer(models_with_counts, many=True).data,
        })

class AssetTypeViewSet(viewsets.ModelViewSet):
    queryset = AssetType.objects.all()
    serializer_class = AssetTypeSerializer
    filterset_fields = ['is_active', 'is_accessory']
    search_fields = ['label', 'value', 'description']
    ordering_fields = ['display_order', 'label', 'value']
    ordering = ['display_order', 'label']

class AssetTypeGroupViewSet(viewsets.ModelViewSet):
    queryset = AssetTypeGroup.objects.all()
    serializer_class = AssetTypeGroupSerializer
    filterset_fields = ['is_active', 'asset_type']
    search_fields = ['group_name']
    ordering_fields = ['display_order', 'group_name']
    ordering = ['display_order', 'group_name']

class AssetStatusViewSet(viewsets.ModelViewSet):
    queryset = AssetStatus.objects.all()
    serializer_class = AssetStatusSerializer
    filterset_fields = ['is_active', 'is_final_status']
    search_fields = ['label', 'value', 'description']
    ordering_fields = ['display_order', 'label', 'value']
    ordering = ['display_order', 'label']

class AssetStatusGroupingViewSet(viewsets.ModelViewSet):
    queryset = AssetStatusGrouping.objects.all()
    serializer_class = AssetStatusGroupingSerializer
    filterset_fields = ['asset_status']
    search_fields = ['group_name']
    ordering_fields = ['group_name', 'asset_status']
    ordering = ['group_name', 'asset_status']

class AssetModelViewSet(viewsets.ModelViewSet):
    queryset = AssetModel.objects.all()
    serializer_class = AssetModelSerializer
    filterset_fields = ['is_active', 'asset_type']
    search_fields = ['name', 'model_number']
    ordering_fields = ['name', 'model_number']
    ordering = ['name']

class AccessoryTypeViewSet(viewsets.ModelViewSet):
    queryset = AccessoryType.objects.all()
    serializer_class = AccessoryTypeSerializer
    filterset_fields = ['is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['name']
    ordering = ['name']

class AccessoryGroupingViewSet(viewsets.ModelViewSet):
    queryset = AccessoryGrouping.objects.all()
    serializer_class = AccessoryGroupingSerializer
    filterset_fields = ['accessory_type', 'asset']
    search_fields = ['accessory_type__name']
    ordering_fields = ['accessory_type__name']
    ordering = ['accessory_type__name']