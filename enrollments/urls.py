from django.urls import path
from . import views

app_name = 'enrollments'

urlpatterns = [
    path('enroll/<int:course_id>/', views.enroll_course, name='enroll'),
    path('my-learning/', views.my_enrollments, name='my_enrollments'),
]