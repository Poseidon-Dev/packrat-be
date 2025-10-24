from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EntityDisplayConfigViewSet, SearchableFieldViewSet

router = DefaultRouter()
router.register(r'entity-display-configs', EntityDisplayConfigViewSet)
router.register(r'searchable-fields', SearchableFieldViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
