from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.api_root, name='api-v1-root'),
    path('assets/', include('api.v1.assets.urls')),
    path('employees/', include('api.v1.employees.urls')),
    path('business-units/', include('api.v1.business_units.urls')),
    path('manufacturers/', include('api.v1.manufacturers.urls')),
    path('qa/', include('api.v1.qa.urls')),
    path('returns/', include('api.v1.returns.urls')),
    path('provisioning/', include('api.v1.provisioning.urls')),
    path('shipping/', include('api.v1.shipping.urls')),
    path('audit/', include('api.v1.audit.urls')),
    path('integrations/', include('api.v1.integrations.urls')),
    path('security/', include('api.v1.security.urls')),
    path('system-config/', include('api.v1.system_config.urls')),
]
