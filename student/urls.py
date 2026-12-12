from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.student_login, name='student_login'),
    path('signup/', views.student_signup, name='student_signup'),
    path('logout/', views.student_logout, name='student_logout'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
]