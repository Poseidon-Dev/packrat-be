from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AssetTypeViewSet, AssetTypeGroupViewSet, AssetStatusViewSet, 
    AssetStatusGroupingViewSet, AssetModelViewSet, AccessoryTypeViewSet, 
    AccessoryGroupingViewSet, AssetViewSet
)

router = DefaultRouter()
router.register(r'types', AssetTypeViewSet)
router.register(r'type-groups', AssetTypeGroupViewSet)
router.register(r'statuses', AssetStatusViewSet)
router.register(r'status-groupings', AssetStatusGroupingViewSet)
router.register(r'models', AssetModelViewSet)
router.register(r'accessory-types', AccessoryTypeViewSet)
router.register(r'accessory-groupings', AccessoryGroupingViewSet)
router.register(r'assets', AssetViewSet)

urlpatterns = [
    path('', include(router.urls)),
]