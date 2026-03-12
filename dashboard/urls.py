from django.urls import path
from . import views

urlpatterns = [

    path('', views.dashboard, name='dashboard'),

    path('api/scan/', views.scan_api, name='scan_api'),
    
    path('api/latest-scans/', views.latest_scans),
    
    path('api/scan-chart/', views.scan_chart),

]