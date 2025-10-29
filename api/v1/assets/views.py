from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend, FilterSet, CharFilter, NumberFilter
from django_filters import Filter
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

class NormalizedAssetTypeFilter(Filter):
    def filter(self, qs, value):
        if value:
            # Normalize the input: convert spaces to underscores and make lowercase
            normalized_value = value.replace(' ', '_').lower()
            return qs.filter(asset_model__asset_type__value__iexact=normalized_value)
        return qs

class AssetFilterSet(FilterSet):
    # Basic filters - case insensitive
    status = CharFilter(field_name='status', lookup_expr='iexact')
    asset_model = CharFilter(field_name='asset_model', lookup_expr='exact')
    asset_model__asset_type__value = NormalizedAssetTypeFilter()
    
    # Asset type filters - case insensitive
    asset_model__asset_type__value__icontains = CharFilter(field_name='asset_model__asset_type__value', lookup_expr='icontains')
    asset_model__asset_type__value__not_icontains = CharFilter(field_name='asset_model__asset_type__value', lookup_expr='not_icontains')
    asset_model__asset_type__value__ne = CharFilter(field_name='asset_model__asset_type__value', lookup_expr='ne')
    asset_model__asset_type__value__in = CharFilter(field_name='asset_model__asset_type__value', lookup_expr='in')
    asset_model__asset_type__value__not_in = CharFilter(field_name='asset_model__asset_type__value', lookup_expr='not_in')
    
    # Advanced filters for QueryBuilder - all case insensitive
    business_unit__name = CharFilter(field_name='business_unit__name', lookup_expr='icontains')
    business_unit__name__icontains = CharFilter(field_name='business_unit__name', lookup_expr='icontains')
    business_unit__name__not_icontains = CharFilter(field_name='business_unit__name', lookup_expr='not_icontains')
    business_unit__name__ne = CharFilter(field_name='business_unit__name', lookup_expr='ne')
    business_unit__name__in = CharFilter(field_name='business_unit__name', lookup_expr='in')
    business_unit__name__not_in = CharFilter(field_name='business_unit__name', lookup_expr='not_in')
    
    manufacturer__name = CharFilter(field_name='manufacturer__name', lookup_expr='icontains')
    manufacturer__name__icontains = CharFilter(field_name='manufacturer__name', lookup_expr='icontains')
    manufacturer__name__not_icontains = CharFilter(field_name='manufacturer__name', lookup_expr='not_icontains')
    manufacturer__name__ne = CharFilter(field_name='manufacturer__name', lookup_expr='ne')
    manufacturer__name__in = CharFilter(field_name='manufacturer__name', lookup_expr='in')
    manufacturer__name__not_in = CharFilter(field_name='manufacturer__name', lookup_expr='not_in')
    
    asset_model__name = CharFilter(field_name='asset_model__name', lookup_expr='icontains')
    asset_model__name__icontains = CharFilter(field_name='asset_model__name', lookup_expr='icontains')
    asset_model__name__not_icontains = CharFilter(field_name='asset_model__name', lookup_expr='not_icontains')
    asset_model__name__ne = CharFilter(field_name='asset_model__name', lookup_expr='ne')
    asset_model__name__in = CharFilter(field_name='asset_model__name', lookup_expr='in')
    asset_model__name__not_in = CharFilter(field_name='asset_model__name', lookup_expr='not_in')
    
    # Status filters - case insensitive
    status__ne = CharFilter(field_name='status', lookup_expr='ne')
    status__in = CharFilter(field_name='status', lookup_expr='in')
    status__not_in = CharFilter(field_name='status', lookup_expr='not_in')
    
    asset_tag = CharFilter(field_name='asset_tag', lookup_expr='icontains')
    asset_tag__icontains = CharFilter(field_name='asset_tag', lookup_expr='icontains')
    asset_tag__not_icontains = CharFilter(field_name='asset_tag', lookup_expr='not_icontains')
    asset_tag__ne = CharFilter(field_name='asset_tag', lookup_expr='ne')
    asset_tag__in = CharFilter(field_name='asset_tag', lookup_expr='in')
    asset_tag__not_in = CharFilter(field_name='asset_tag', lookup_expr='not_in')
    
    serial_number = CharFilter(field_name='serial_number', lookup_expr='icontains')
    serial_number__icontains = CharFilter(field_name='serial_number', lookup_expr='icontains')
    serial_number__not_icontains = CharFilter(field_name='serial_number', lookup_expr='not_icontains')
    serial_number__ne = CharFilter(field_name='serial_number', lookup_expr='ne')
    serial_number__in = CharFilter(field_name='serial_number', lookup_expr='in')
    serial_number__not_in = CharFilter(field_name='serial_number', lookup_expr='not_in')
    
    # Cost filters - numeric, no case sensitivity needed
    cost = NumberFilter(field_name='cost', lookup_expr='exact')
    cost__ne = NumberFilter(field_name='cost', lookup_expr='ne')
    cost__gt = NumberFilter(field_name='cost', lookup_expr='gt')
    cost__gte = NumberFilter(field_name='cost', lookup_expr='gte')
    cost__lt = NumberFilter(field_name='cost', lookup_expr='lt')
    cost__lte = NumberFilter(field_name='cost', lookup_expr='lte')
    cost__in = CharFilter(field_name='cost', lookup_expr='in')
    cost__not_in = CharFilter(field_name='cost', lookup_expr='not_in')
    
    # Assigned to filters - case insensitive
    assigned_to__first_name = CharFilter(field_name='assigned_to__first_name', lookup_expr='icontains')
    assigned_to__first_name__icontains = CharFilter(field_name='assigned_to__first_name', lookup_expr='icontains')
    assigned_to__first_name__not_icontains = CharFilter(field_name='assigned_to__first_name', lookup_expr='not_icontains')
    assigned_to__first_name__ne = CharFilter(field_name='assigned_to__first_name', lookup_expr='ne')
    assigned_to__first_name__in = CharFilter(field_name='assigned_to__first_name', lookup_expr='in')
    assigned_to__first_name__not_in = CharFilter(field_name='assigned_to__first_name', lookup_expr='not_in')
    
    assigned_to__email = CharFilter(field_name='assigned_to__email', lookup_expr='icontains')
    assigned_to__email__icontains = CharFilter(field_name='assigned_to__email', lookup_expr='icontains')
    assigned_to__email__not_icontains = CharFilter(field_name='assigned_to__email', lookup_expr='not_icontains')
    assigned_to__email__ne = CharFilter(field_name='assigned_to__email', lookup_expr='ne')
    assigned_to__email__in = CharFilter(field_name='assigned_to__email', lookup_expr='in')
    assigned_to__email__not_in = CharFilter(field_name='assigned_to__email', lookup_expr='not_in')
    
    # Specification filters - case insensitive
    cpu = CharFilter(field_name='cpu', lookup_expr='icontains')
    cpu__icontains = CharFilter(field_name='cpu', lookup_expr='icontains')
    cpu__not_icontains = CharFilter(field_name='cpu', lookup_expr='not_icontains')
    cpu__ne = CharFilter(field_name='cpu', lookup_expr='ne')
    cpu__in = CharFilter(field_name='cpu', lookup_expr='in')
    cpu__not_in = CharFilter(field_name='cpu', lookup_expr='not_in')
    
    operating_system = CharFilter(field_name='operating_system', lookup_expr='icontains')
    operating_system__icontains = CharFilter(field_name='operating_system', lookup_expr='icontains')
    operating_system__not_icontains = CharFilter(field_name='operating_system', lookup_expr='not_icontains')
    operating_system__ne = CharFilter(field_name='operating_system', lookup_expr='ne')
    operating_system__in = CharFilter(field_name='operating_system', lookup_expr='in')
    operating_system__not_in = CharFilter(field_name='operating_system', lookup_expr='not_in')
    
    ram = CharFilter(field_name='ram', lookup_expr='icontains')
    ram__icontains = CharFilter(field_name='ram', lookup_expr='icontains')
    ram__not_icontains = CharFilter(field_name='ram', lookup_expr='not_icontains')
    ram__ne = CharFilter(field_name='ram', lookup_expr='ne')
    ram__in = CharFilter(field_name='ram', lookup_expr='in')
    ram__not_in = CharFilter(field_name='ram', lookup_expr='not_in')
    
    storage = CharFilter(field_name='storage', lookup_expr='icontains')
    storage__icontains = CharFilter(field_name='storage', lookup_expr='icontains')
    storage__not_icontains = CharFilter(field_name='storage', lookup_expr='not_icontains')
    storage__ne = CharFilter(field_name='storage', lookup_expr='ne')
    storage__in = CharFilter(field_name='storage', lookup_expr='in')
    storage__not_in = CharFilter(field_name='storage', lookup_expr='not_in')
    
    screen_size = CharFilter(field_name='screen_size', lookup_expr='icontains')
    screen_size__icontains = CharFilter(field_name='screen_size', lookup_expr='icontains')
    screen_size__not_icontains = CharFilter(field_name='screen_size', lookup_expr='not_icontains')
    screen_size__ne = CharFilter(field_name='screen_size', lookup_expr='ne')
    screen_size__in = CharFilter(field_name='screen_size', lookup_expr='in')
    screen_size__not_in = CharFilter(field_name='screen_size', lookup_expr='not_in')
    
    class Meta:
        model = Asset
        fields = [
            'status', 'business_unit', 'assigned_to', 'manufacturer', 'asset_model', 'asset_model__asset_type__value',
            'asset_model__asset_type__value__icontains', 'asset_model__asset_type__value__not_icontains', 
            'asset_model__asset_type__value__ne', 'asset_model__asset_type__value__in', 'asset_model__asset_type__value__not_in',
            'business_unit__name', 'manufacturer__name', 'asset_model__name', 'asset_tag', 'serial_number', 'cost',
            'assigned_to__first_name', 'assigned_to__email'
        ]

class AssetViewSet(viewsets.ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer
    filterset_class = AssetFilterSet
    filter_backends = [DjangoFilterBackend]
    pagination_class = CustomPageNumberPagination
    search_fields = ['name', 'asset_tag', 'serial_number']
    ordering_fields = ['created_date', 'updated_date', 'name', 'asset_tag']
    ordering = ['-created_date']

    def get_queryset(self):
        """
        Exclude retired assets by default unless explicitly requested
        """
        queryset = Asset.objects.all()
        
        # Check if user wants to include retired assets
        include_retired = self.request.query_params.get('include_retired', 'false').lower() == 'true'
        
        if not include_retired:
            queryset = queryset.exclude(status='retired')
        
        return queryset

    def update(self, request, *args, **kwargs):
        print(f"=== ASSET UPDATE DEBUG ===")
        print(f"Asset ID: {kwargs.get('pk')}")
        print(f"Request data: {request.data}")
        
        # Get the current asset
        instance = self.get_object()
        print(f"Current asset data: {instance.__dict__}")
        
        # Call the parent update method
        response = super().update(request, *args, **kwargs)
        
        # Get the updated asset
        updated_instance = self.get_object()
        print(f"Updated asset data: {updated_instance.__dict__}")
        
        return response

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

        # NEW: normalize once, reuse everywhere
        normalized_asset_type = None
        if asset_type:
            normalized_asset_type = asset_type.replace(' ', '_').lower()
        
        # Get advanced filter parameters
        advanced_filters = {}
        for key, value in request.query_params.items():
            if key not in ['asset_status', 'asset_type', 'asset_model', 'business_unit']:
                advanced_filters[key] = value
        
        # Build base asset filter (case-insensitive)
        asset_filter = Q(is_active=True)
        if asset_status:
            asset_filter &= Q(status__iexact=asset_status)
        if normalized_asset_type:  # was: if asset_type: and using raw asset_type
            asset_filter &= Q(asset_model__asset_type__value__iexact=normalized_asset_type)
        if asset_model:
            asset_filter &= Q(asset_model=asset_model)
        if business_unit:
            asset_filter &= Q(business_unit=business_unit)
        
        # Apply advanced filters
        for key, value in advanced_filters.items():
            if '__' in key:
                # Handle lookup expressions like 'business_unit__name__icontains'
                field_parts = key.split('__')
                field_name = '__'.join(field_parts[:-1])  # Remove the last part (lookup)
                lookup_expr = field_parts[-1]
                
                if lookup_expr == 'icontains':
                    asset_filter &= Q(**{f"{field_name}__icontains": value})
                elif lookup_expr == 'not_icontains':
                    asset_filter &= ~Q(**{f"{field_name}__icontains": value})
                elif lookup_expr == 'ne':
                    asset_filter &= ~Q(**{field_name: value})
                elif lookup_expr == 'in':
                    values = value.split(',') if ',' in value else [value]
                    asset_filter &= Q(**{f"{field_name}__in": values})
                elif lookup_expr == 'not_in':
                    values = value.split(',') if ',' in value else [value]
                    asset_filter &= ~Q(**{f"{field_name}__in": values})
                elif lookup_expr in ['gt', 'gte', 'lt', 'lte']:
                    asset_filter &= Q(**{f"{field_name}__{lookup_expr}": value})
                else:
                    # Default to exact match
                    asset_filter &= Q(**{key: value})
            else:
                # Simple field match
                asset_filter &= Q(**{key: value})

        # --- Asset Types with counts (via AssetModel -> Asset) ---
        # Build type-specific filter (exclude asset_model filter since we're on AssetType)
        type_filter = Q(is_active=True)
        
        # Exclude retired assets by default
        # type_filter &= ~Q(models__assets__status__iexact='retired')
        
        if asset_status:
            type_filter &= Q(models__assets__status__iexact=asset_status)
        if normalized_asset_type:  # was comparing to raw asset_type
            type_filter &= Q(value__iexact=normalized_asset_type)
        if asset_model:
            type_filter &= Q(models__id=asset_model)
        if business_unit:
            type_filter &= Q(models__assets__business_unit=business_unit)
        
        # Apply advanced filters to type filter (affects which types are shown)
        for key, value in advanced_filters.items():
            if key.startswith('asset_model__') and not key.startswith('asset_model__asset_type__'):
                # Advanced model filters affect type counts via the asset relationship
                # Map asset_model__name to models__assets__asset_model__name
                if key == 'asset_model__name':
                    type_filter &= Q(models__assets__asset_model__name__icontains=value)
                elif key == 'asset_model__name__icontains':
                    type_filter &= Q(models__assets__asset_model__name__icontains=value)
                elif key == 'asset_model__name__not_icontains':
                    type_filter &= ~Q(models__assets__asset_model__name__icontains=value)
                elif key == 'asset_model__name__ne':
                    type_filter &= ~Q(models__assets__asset_model__name=value)
                elif key == 'asset_model__name__in':
                    values = value.split(',') if ',' in value else [value]
                    type_filter &= Q(models__assets__asset_model__name__in=values)
                elif key == 'asset_model__name__not_in':
                    values = value.split(',') if ',' in value else [value]
                    type_filter &= ~Q(models__assets__asset_model__name__in=values)
                # Add more model field mappings as needed
            elif key.startswith('asset_model__asset_type__'):
                # Advanced asset type filters - these are already on the AssetType model
                if key == 'asset_model__asset_type__value':
                    type_filter &= Q(value__icontains=value)
                elif key == 'asset_model__asset_type__value__icontains':
                    type_filter &= Q(value__icontains=value)
                elif key == 'asset_model__asset_type__value__not_icontains':
                    type_filter &= ~Q(value__icontains=value)
                elif key == 'asset_model__asset_type__value__ne':
                    type_filter &= ~Q(value=value)
                elif key == 'asset_model__asset_type__value__in':
                    values = value.split(',') if ',' in value else [value]
                    type_filter &= Q(value__in=values)
                elif key == 'asset_model__asset_type__value__not_in':
                    values = value.split(',') if ',' in value else [value]
                    type_filter &= ~Q(value__in=values)
            else:
                # Apply other advanced filters to type filter via the asset relationship
                if key.startswith('assigned_to__'):
                    type_filter &= Q(**{f"models__assets__{key}": value})
                elif key.startswith('business_unit__'):
                    type_filter &= Q(**{f"models__assets__{key}": value})
                elif key.startswith('manufacturer__'):
                    type_filter &= Q(**{f"models__assets__{key}": value})
                elif key in ['asset_tag', 'serial_number', 'cost']:
                    type_filter &= Q(**{f"models__assets__{key}": value})
        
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
        
        # Exclude retired assets by default
        status_count_filter &= ~Q(status__iexact='retired')
        
        if normalized_asset_type:  # reuse normalized instead of recomputing
            status_count_filter &= Q(asset_model__asset_type__value__iexact=normalized_asset_type)
        if asset_model:
            status_count_filter &= Q(asset_model=asset_model)
        if business_unit:
            status_count_filter &= Q(business_unit=business_unit)
        # Note: We intentionally exclude asset_status filter here
        
        # Apply advanced filters to status count filter
        for key, value in advanced_filters.items():
            if '__' in key:
                field_parts = key.split('__')
                field_name = '__'.join(field_parts[:-1])
                lookup_expr = field_parts[-1]
                
                if lookup_expr == 'icontains':
                    status_count_filter &= Q(**{f"{field_name}__icontains": value})
                elif lookup_expr == 'not_icontains':
                    status_count_filter &= ~Q(**{f"{field_name}__icontains": value})
                elif lookup_expr == 'ne':
                    status_count_filter &= ~Q(**{field_name: value})
                elif lookup_expr == 'in':
                    values = value.split(',') if ',' in value else [value]
                    status_count_filter &= Q(**{f"{field_name}__in": values})
                elif lookup_expr == 'not_in':
                    values = value.split(',') if ',' in value else [value]
                    status_count_filter &= ~Q(**{f"{field_name}__in": values})
                elif lookup_expr in ['gt', 'gte', 'lt', 'lte']:
                    status_count_filter &= Q(**{f"{field_name}__{lookup_expr}": value})
                else:
                    status_count_filter &= Q(**{key: value})
            else:
                status_count_filter &= Q(**{key: value})
        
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
        
        # Exclude retired assets by default
        # model_filter &= ~Q(assets__status__iexact='retired')
        
        if asset_status:
            model_filter &= Q(assets__status__iexact=asset_status)
        if normalized_asset_type:  # reuse normalized instead of recomputing
            model_filter &= Q(asset_type__value__iexact=normalized_asset_type)
        if asset_model:
            model_filter &= Q(id=asset_model)
        if business_unit:
            model_filter &= Q(assets__business_unit=business_unit)
        
        # Apply advanced filters to model filter (affects which models are shown)
        for key, value in advanced_filters.items():
            if key.startswith('asset_model__') and not key.startswith('asset_model__asset_type__'):
                # Advanced model filters - these are directly on the AssetModel
                if key == 'asset_model__name':
                    model_filter &= Q(name__icontains=value)
                elif key == 'asset_model__name__icontains':
                    model_filter &= Q(name__icontains=value)
                elif key == 'asset_model__name__not_icontains':
                    model_filter &= ~Q(name__icontains=value)
                elif key == 'asset_model__name__ne':
                    model_filter &= ~Q(name=value)
                elif key == 'asset_model__name__in':
                    values = value.split(',') if ',' in value else [value]
                    model_filter &= Q(name__in=values)
                elif key == 'asset_model__name__not_in':
                    values = value.split(',') if ',' in value else [value]
                    model_filter &= ~Q(name__in=values)
                # Add more model field mappings as needed
            elif key.startswith('asset_model__asset_type__'):
                # Advanced asset type filters affect model counts
                if key == 'asset_model__asset_type__value':
                    model_filter &= Q(asset_type__value__icontains=value)
                elif key == 'asset_model__asset_type__value__icontains':
                    model_filter &= Q(asset_type__value__icontains=value)
                elif key == 'asset_model__asset_type__value__not_icontains':
                    model_filter &= ~Q(asset_type__value__icontains=value)
                elif key == 'asset_model__asset_type__value__ne':
                    model_filter &= ~Q(asset_type__value=value)
                elif key == 'asset_model__asset_type__value__in':
                    values = value.split(',') if ',' in value else [value]
                    model_filter &= Q(asset_type__value__in=values)
                elif key == 'asset_model__asset_type__value__not_in':
                    values = value.split(',') if ',' in value else [value]
                    model_filter &= ~Q(asset_type__value__in=values)
            else:
                # Apply other advanced filters to model filter via the asset relationship
                if key.startswith('assigned_to__'):
                    model_filter &= Q(**{f"assets__{key}": value})
                elif key.startswith('business_unit__'):
                    model_filter &= Q(**{f"assets__{key}": value})
                elif key.startswith('manufacturer__'):
                    model_filter &= Q(**{f"assets__{key}": value})
                elif key in ['asset_tag', 'serial_number', 'cost']:
                    model_filter &= Q(**{f"assets__{key}": value})
            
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

    @action(detail=False, methods=['get'], url_path='staged', url_name='staged')
    def staged_assets(self, request):
        """
        Get all assets in staging status grouped by assigned employee
        Returns:
        - groupings: List of employee groupings with their assets
        - total_groupings: Count of unique employees with staged assets
        - total_assets: Total count of staged assets
        """
        from employees.models import Employee
        
        # Get all assets in staging status with their assigned employee
        staged_assets = Asset.objects.filter(
            status='in_staging',
            is_active=True
        ).select_related('assigned_to', 'asset_model', 'asset_model__asset_type', 'business_unit')
        
        # Group by assigned employee
        groupings = {}
        for asset in staged_assets:
            employee_id = asset.assigned_to.id if asset.assigned_to else 'unassigned'
            
            if employee_id not in groupings:
                groupings[employee_id] = {
                    'employee': {
                        'id': asset.assigned_to.id if asset.assigned_to else None,
                        'first_name': asset.assigned_to.first_name if asset.assigned_to else 'Unassigned',
                        'last_name': asset.assigned_to.last_name if asset.assigned_to else '',
                        'email': asset.assigned_to.email if asset.assigned_to else '',
                        'employee_id': asset.assigned_to.employee_id if asset.assigned_to else '',
                        'business_unit_name': asset.assigned_to.business_unit.name if asset.assigned_to and asset.assigned_to.business_unit else '',
                    },
                    'assets': []
                }
            
            # Add asset data
            groupings[employee_id]['assets'].append({
                'id': asset.id,
                'asset_tag': asset.asset_tag,
                'name': asset.name,
                'serial_number': asset.serial_number,
                'status': asset.status,
                'asset_model': {
                    'id': asset.asset_model.id if asset.asset_model else None,
                    'name': asset.asset_model.name if asset.asset_model else 'Unknown Model',
                    'asset_type': {
                        'value': asset.asset_model.asset_type.value if asset.asset_model and asset.asset_model.asset_type else 'unknown',
                        'label': asset.asset_model.asset_type.label if asset.asset_model and asset.asset_model.asset_type else 'Unknown Type'
                    }
                } if asset.asset_model else None,
                'location': asset.location,
                'created_date': asset.created_date.isoformat() if asset.created_date else None,
                'updated_date': asset.updated_date.isoformat() if asset.updated_date else None,
            })
        
        # Convert to list format
        groupings_list = list(groupings.values())
        
        return Response({
            'groupings': groupings_list,
            'total_groupings': len(groupings_list),
            'total_assets': sum(len(group['assets']) for group in groupings_list)
        })

    @action(detail=False, methods=['get'], url_path='provisioning-queue', url_name='provisioning_queue')
    def provisioning_queue(self, request):
        """
        Get all assets in pending_qa or in_qa status grouped by assigned employee
        Returns:
        - groupings: List of employee groupings with their assets
        - total_groupings: Count of unique employees with assets in queue
        - total_assets: Total count of assets in queue
        """
        from employees.models import Employee
        
        # Get all assets in pending_qa or in_qa status with their assigned employee
        queue_assets = Asset.objects.filter(
            status__in=['pending_qa', 'in_qa'],
            is_active=True
        ).select_related('assigned_to', 'asset_model', 'asset_model__asset_type', 'business_unit')
        
        # Group by assigned employee
        groupings = {}
        for asset in queue_assets:
            employee_id = asset.assigned_to.id if asset.assigned_to else 'unassigned'
            
            if employee_id not in groupings:
                groupings[employee_id] = {
                    'employee': {
                        'id': asset.assigned_to.id if asset.assigned_to else None,
                        'first_name': asset.assigned_to.first_name if asset.assigned_to else 'Unassigned',
                        'last_name': asset.assigned_to.last_name if asset.assigned_to else '',
                        'email': asset.assigned_to.email if asset.assigned_to else '',
                        'employee_id': asset.assigned_to.employee_id if asset.assigned_to else '',
                        'business_unit_name': asset.assigned_to.business_unit.name if asset.assigned_to and asset.assigned_to.business_unit else '',
                    },
                    'assets': []
                }
            
            # Add asset data
            groupings[employee_id]['assets'].append({
                'id': asset.id,
                'asset_tag': asset.asset_tag,
                'name': asset.name,
                'serial_number': asset.serial_number,
                'status': asset.status,
                'asset_model': {
                    'id': asset.asset_model.id if asset.asset_model else None,
                    'name': asset.asset_model.name if asset.asset_model else 'Unknown Model',
                    'asset_type': {
                        'value': asset.asset_model.asset_type.value if asset.asset_model and asset.asset_model.asset_type else 'unknown',
                        'label': asset.asset_model.asset_type.label if asset.asset_model and asset.asset_model.asset_type else 'Unknown Type'
                    }
                } if asset.asset_model else None,
                'location': asset.location,
                'created_date': asset.created_date.isoformat() if asset.created_date else None,
                'updated_date': asset.updated_date.isoformat() if asset.updated_date else None,
            })
        
        # Convert to list format
        groupings_list = list(groupings.values())
        
        return Response({
            'groupings': groupings_list,
            'total_groupings': len(groupings_list),
            'total_assets': sum(len(group['assets']) for group in groupings_list)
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