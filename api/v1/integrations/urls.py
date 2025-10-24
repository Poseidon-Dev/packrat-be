from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IntegrationViewSet, EntityRelationshipViewSet

router = DefaultRouter()
router.register(r'integrations', IntegrationViewSet)
router.register(r'entity-relationships', EntityRelationshipViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
