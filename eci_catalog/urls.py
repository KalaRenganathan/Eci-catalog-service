# eci_catalog/urls.py
from django.contrib import admin
from django.urls import path, include,re_path
from django.http import HttpResponse 
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

def metrics_view(_request):
    return HttpResponse(generate_latest(), content_type=CONTENT_TYPE_LATEST)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('v1/catalog/', include('catalog.urls')),              # mount the app
    path('v1/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('v1/docs/', SpectacularSwaggerView.as_view(url_name='schema')),
    path("v1/", include("catalog.pricing.urls")),
    #path("metrics", metrics_view), 
    #path("metrics/", metrics_view),  
    re_path(r"^metrics/?$", metrics_view),   # <-- keep this at root
]
