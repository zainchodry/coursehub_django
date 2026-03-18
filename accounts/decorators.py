from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import user_passes_test

def student_required(view_func):
    def check_user(user):
        if not user.is_authenticated:
            return False
        if user.role == 'student':
            return True
        raise PermissionDenied
    return user_passes_test(check_user)(view_func)

def instructor_required(view_func):
    def check_user(user):
        if not user.is_authenticated:
            return False
        if getattr(user, 'role', '') in ['instructor', 'admin'] or user.is_superuser:
            return True
        raise PermissionDenied
    return user_passes_test(check_user)(view_func)

def admin_required(view_func):
    def check_user(user):
        if not user.is_authenticated:
            return False
        if getattr(user, 'role', '') == 'admin' or user.is_superuser:
            return True
        raise PermissionDenied
    return user_passes_test(check_user)(view_func)
