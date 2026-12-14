from functools import wraps
from django.contrib import messages
from django.shortcuts import redirect


def is_superadmin_user(user):
    if not user or not user.is_authenticated:
        return False
    return user.is_superuser or user.groups.filter(name='superadmin').exists()


def superadmin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not is_superadmin_user(request.user):
            messages.error(request, "Halaman ini hanya dapat diakses oleh Super Admin.")
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return _wrapped_view