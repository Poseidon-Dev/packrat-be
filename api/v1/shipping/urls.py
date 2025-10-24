from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ShippingHistoryViewSet, ShippingStagingViewSet

router = DefaultRouter()
router.register(r'shipping-history', ShippingHistoryViewSet)
router.register(r'shipping-staging', ShippingStagingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
