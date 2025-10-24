from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from audit.models import AuditTrail
from .serializers import AuditTrailSerializer


class AuditTrailViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for audit trail entries
    """
    queryset = AuditTrail.objects.all()
    serializer_class = AuditTrailSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['entity_type', 'entity_id', 'action']
    ordering_fields = ['timestamp', 'created_date']
    ordering = ['-timestamp']  # Default to newest first
    
    @action(detail=False, methods=['get'])
    def by_entity(self, request):
        """
        Get audit trails for a specific entity
        Query params:
        - entity_type: Type of entity (e.g., 'asset', 'employee')
        - entity_id: ID of the entity
        - action: Optional filter by action type
        """
        entity_type = request.query_params.get('entity_type')
        entity_id = request.query_params.get('entity_id')
        action_filter = request.query_params.get('action')
        
        if not entity_type or not entity_id:
            return Response(
                {'error': 'entity_type and entity_id are required'}, 
                status=400
            )
        
        queryset = self.get_queryset().filter(
            entity_type=entity_type,
            entity_id=entity_id
        )
        
        if action_filter:
            queryset = queryset.filter(action=action_filter)
        
        # Order by newest first
        queryset = queryset.order_by('-timestamp')
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)