from django.shortcuts import redirect


def instructor_required(view_func):
    def wrapper(request, *args, **kwargs):

        if request.user.role not in ['instructor', 'admin']:
            return redirect('course_list')

        return view_func(request, *args, **kwargs)

    return wrapper


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):

        if request.user.role != 'admin':
            return redirect('course_list')

        return view_func(request, *args, **kwargs)

    return wrapper