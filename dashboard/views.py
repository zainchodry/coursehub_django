from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import models
from accounts.models import User
from courses.models import Course
from enrollments.models import Enrollment, Payment
from accounts.decorators import admin_required, instructor_required, student_required

@login_required
@admin_required
def admin_dashboard(request):
    data = {
        'total_students': User.objects.filter(role='student').count(),
        'total_instructors': User.objects.filter(role='instructor').count(),
        'total_courses': Course.objects.count(),
        'total_enrollments': Enrollment.objects.count(),
        'recent_users': User.objects.order_by('-date_joined')[:5]
    }
    return render(request, 'dashboard/admin_dashboard.html', {'data': data})

@login_required
@instructor_required
def instructor_dashboard(request):
    my_courses = Course.objects.filter(instructor=request.user)
    total_students = Enrollment.objects.filter(course__in=my_courses).count()
    
    data = {
        'total_courses': my_courses.count(),
        'total_students': total_students,
        'my_courses': my_courses.order_by('-created_at')[:10]
    }
    return render(request, 'dashboard/instructor_dashboard.html', {'data': data})

@login_required
@student_required
def student_dashboard(request):
    enrollments = Enrollment.objects.filter(student=request.user).select_related('course', 'course__instructor')
    
    # Mock some progress data for the UI
    for e in enrollments:
        e.mock_progress = (e.id * 13) % 100
        
    context = {
        'enrollments': enrollments
    }
    return render(request, 'dashboard/student_dashboard.html', context)


@login_required
def dashboard(request):
    if request.user.role == 'admin':
        return redirect('dashboard:admin_dashboard')
    elif request.user.role == 'instructor':
        return redirect('dashboard:instructor_dashboard')
    elif request.user.role == 'student':
        return redirect('dashboard:student_dashboard')
    return redirect('home')