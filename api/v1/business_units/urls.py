from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BusinessUnitViewSet

router = DefaultRouter()
router.register(r'business-units', BusinessUnitViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
