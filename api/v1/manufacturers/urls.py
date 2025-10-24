from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ManufacturerViewSet, DeviceQualityViewSet

router = DefaultRouter()
router.register(r'manufacturers', ManufacturerViewSet)
router.register(r'device-qualities', DeviceQualityViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
