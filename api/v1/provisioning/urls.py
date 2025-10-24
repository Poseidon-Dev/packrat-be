from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProvisioningStagingViewSet, TechnicianWorkItemViewSet

router = DefaultRouter()
router.register(r'provisioning-staging', ProvisioningStagingViewSet)
router.register(r'technician-work-items', TechnicianWorkItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
