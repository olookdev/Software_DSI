from .decorators import has_group, is_admin_user, is_masteradmin_user, is_superadmin_user


def role_context(request):
    user = request.user
    is_pure_super = bool(
        user
        and user.is_authenticated
        and not user.is_superuser
        and has_group(user, "superadmin")
        and not has_group(user, "masteradmin")
    )
    return {
        "can_access_operasional": is_admin_user(user),
        "can_access_keuangan": is_superadmin_user(user),
        "is_masteradmin": is_masteradmin_user(user),
        "is_pure_superadmin": is_pure_super,
        "is_admin": is_admin_user(user),
        "is_superadmin": is_superadmin_user(user),
    }