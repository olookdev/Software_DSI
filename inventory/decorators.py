from functools import wraps
from django.contrib import messages
from django.shortcuts import redirect


def has_group(user, group_name):
    if not user or not user.is_authenticated:
        return False
    return user.groups.filter(name=group_name).exists()


def is_masteradmin_user(user):
    if not user or not user.is_authenticated:
        return False
    return user.is_superuser or has_group(user, "masteradmin")


def is_superadmin_user(user):
    """Boleh akses Petty Cash & Keuangan (superadmin atau masteradmin)."""
    if not user or not user.is_authenticated:
        return False
    return is_masteradmin_user(user) or has_group(user, "superadmin")


def is_admin_user(user):
    """Boleh akses fitur operasional non-keuangan (admin atau masteradmin)."""
    if not user or not user.is_authenticated:
        return False
    return is_masteradmin_user(user) or has_group(user, "admin")


def operasional_required(view_func):
    """Dipakai di view operasional agar superadmin murni tidak bisa masuk."""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        if not is_admin_user(request.user):
            messages.error(request, "Role ini hanya memiliki akses ke menu Petty Cash & Keuangan.")
            return redirect("keuangan_home")  # sesuaikan dengan URL utama keuangan/petty cash
        return view_func(request, *args, **kwargs)
    return _wrapped_view


def keuangan_required(view_func):
    """Dipakai di view Petty Cash & Keuangan agar admin murni tidak bisa masuk."""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        if not is_superadmin_user(request.user):
            messages.error(request, "Halaman Petty Cash & Keuangan hanya untuk Super Admin atau Master Admin.")
            return redirect("home")
        return view_func(request, *args, **kwargs)
    return _wrapped_view