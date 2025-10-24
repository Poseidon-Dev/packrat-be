from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReturnTemplateViewSet, ReturnChecklistItemViewSet, ReturnInstanceViewSet, ReturnResultViewSet

router = DefaultRouter()
router.register(r'return-templates', ReturnTemplateViewSet)
router.register(r'return-checklist-items', ReturnChecklistItemViewSet)
router.register(r'return-instances', ReturnInstanceViewSet)
router.register(r'return-results', ReturnResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
