from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AuditTrailViewSet, AlertViewSet

router = DefaultRouter()
router.register(r'audit-trail', AuditTrailViewSet)
router.register(r'alerts', AlertViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
