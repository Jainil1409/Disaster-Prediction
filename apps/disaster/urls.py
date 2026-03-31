from django.urls import path
from apps.disaster import views

app_name = 'disaster'

urlpatterns = [
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('prediction/', views.prediction_view, name='prediction'),
    path('prediction/<int:pk>/', views.prediction_detail, name='prediction_detail'),
    path('history/', views.earthquake_history, name='earthquake_history'),
    path('hospital/', views.hospital_system, name='hospital_system'),
    path('training/', views.model_training, name='model_training'),
    
    # API endpoints
    path('api/predict/', views.api_predict, name='api_predict'),
    path('api/data/', views.api_get_data, name='api_get_data'),
]
