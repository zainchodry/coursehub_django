from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('instructor/', views.instructor_dashboard, name='instructor_dashboard'),
    path('student/', views.student_dashboard, name='student_dashboard'),
]