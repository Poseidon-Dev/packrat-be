from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import QATemplateViewSet, QAChecklistItemViewSet, QAInstanceViewSet, QAResultViewSet

router = DefaultRouter()
router.register(r'qa-templates', QATemplateViewSet)
router.register(r'qa-checklist-items', QAChecklistItemViewSet)
router.register(r'qa-instances', QAInstanceViewSet)
router.register(r'qa-results', QAResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
