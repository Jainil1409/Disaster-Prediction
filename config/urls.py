"""
URL configuration for disaster_prediction project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.disaster import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),
    path('api/', include('rest_framework.urls')),
    path('disaster/', include('apps.disaster.urls', namespace='disaster')),
    path('hospital/', include('apps.hospital.urls', namespace='hospital')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
