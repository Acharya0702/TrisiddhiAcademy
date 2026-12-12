from django.urls import path
from . import views

urlpatterns = [
    path('admin-mock/', views.admin_dashboard, name='admin_dashboard'),
    path('control-room-login/', views.custom_admin_login, name='custom_admin_login'), # Naya path
]