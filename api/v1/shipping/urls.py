from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ShippingHistoryViewSet, ShippingStagingViewSet, ShippingBundleViewSet, ShippingLocationViewSet

router = DefaultRouter()
router.register(r'shipping-history', ShippingHistoryViewSet)
router.register(r'shipping-staging', ShippingStagingViewSet)
router.register(r'shipping-bundles', ShippingBundleViewSet)
router.register(r'shipping-locations', ShippingLocationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
