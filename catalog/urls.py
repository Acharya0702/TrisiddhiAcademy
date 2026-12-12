from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.all_courses, name='all_courses'),
    path('checkout/<str:item_type>/<int:item_id>/', views.checkout, name='checkout'),
]