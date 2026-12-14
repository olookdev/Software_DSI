from .decorators import is_superadmin_user


def role_context(request):
    return {
        'is_superadmin': is_superadmin_user(request.user),
    }