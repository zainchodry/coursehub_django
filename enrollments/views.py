from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.decorators import student_required

from .models import Enrollment, Payment
from courses.models import Course

@login_required
@student_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    # Prevent duplicate enrollment
    existing = Enrollment.objects.filter(student=request.user, course=course).exists()
    if existing:
        messages.info(request, "You are already enrolled in this course.")
        return redirect('enrollments:my_enrollments')

    if request.method == "POST":
        # Create Enrollment
        enrollment = Enrollment.objects.create(
            student=request.user,
            course=course,
            status='active',
            whatsapp_group_link=course.whatsapp_group_link
        )

        # Create Mock Payment record
        Payment.objects.create(
            enrollment=enrollment,
            amount=course.price,
            status='success',
            transaction_id='MOCK_' + str(enrollment.id)
        )

        messages.success(request, f"Successfully enrolled in {course.title}!")
        return redirect('enrollments:my_enrollments')

    return render(request, 'enrollments/enrollment_form.html', {
        'course': course
    })

@login_required
@student_required
def my_enrollments(request):
    enrollments = Enrollment.objects.filter(student=request.user).order_by('-enrolled_at')

    return render(request, 'enrollments/my_enrollments.html', {
        'enrollments': enrollments
    })