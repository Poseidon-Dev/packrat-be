from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from security.models import Role, UserRole, UserSettings
from .serializers import RoleSerializer, UserRoleSerializer, UserSettingsSerializer

class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_date']
    ordering = ['name']

class UserRoleViewSet(viewsets.ModelViewSet):
    queryset = UserRole.objects.all()
    serializer_class = UserRoleSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'user_id', 'role']
    search_fields = ['user_id']
    ordering_fields = ['assigned_date', 'created_date']
    ordering = ['-assigned_date']

class UserSettingsViewSet(viewsets.ModelViewSet):
    queryset = UserSettings.objects.all()
    serializer_class = UserSettingsSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['user_id', 'theme', 'language', 'time_zone']
    search_fields = ['user_id']
    ordering_fields = ['created_date', 'updated_date']
    ordering = ['user_id']
