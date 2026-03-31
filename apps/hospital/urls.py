from django.urls import path
from apps.hospital import views

app_name = 'hospital'

urlpatterns = [
    path('list/', views.hospital_list, name='hospital_list'),
    path('<int:pk>/', views.hospital_detail, name='hospital_detail'),
    path('api/nearby/', views.api_nearby_hospitals, name='api_nearby_hospitals'),
]
