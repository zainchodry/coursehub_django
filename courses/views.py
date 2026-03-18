from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course, Category
from .forms import CourseForm
from accounts.decorators import instructor_required
from django.contrib import messages
from django.db.models import Q

def course_list(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    
    courses = Course.objects.all()
    categories = Category.objects.all()
    
    if query:
        courses = courses.filter(Q(title__icontains=query) | Q(description__icontains=query))
        
    if category_id:
        courses = courses.filter(category_id=category_id)

    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'categories': categories
    })


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    is_enrolled = False
    
    if request.user.is_authenticated:
        # Check if user is enrolled
        from enrollments.models import Enrollment
        is_enrolled = Enrollment.objects.filter(student=request.user, course=course).exists()

    return render(request, 'courses/course_detail.html', {
        'course': course,
        'is_enrolled': is_enrolled
    })


@login_required
@instructor_required
def create_course(request):
    form = CourseForm()

    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, "Course Created Successfully")
            return redirect('dashboard:instructor_dashboard')

    return render(request, 'courses/course_form.html', {
        'form': form
    })

@login_required
@instructor_required
def update_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    # Security check: only the instructor who created it can edit it, or admin
    if course.instructor != request.user and getattr(request.user, 'role', '') != 'admin' and not request.user.is_superuser:
        messages.error(request, "You do not have permission to edit this course.")
        return redirect('courses:course_list')

    form = CourseForm(instance=course)

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course Updated Successfully")
            return redirect('courses:course_detail', course.id)

    return render(request, 'courses/course_form.html', {
        'form': form
    })

@login_required
@instructor_required
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if course.instructor != request.user and getattr(request.user, 'role', '') != 'admin' and not request.user.is_superuser:
        messages.error(request, "You do not have permission to delete this course.")
        return redirect('courses:course_list')
        
    course.delete()
    messages.success(request, "Course Deleted Successfully")
    return redirect('dashboard:instructor_dashboard')

