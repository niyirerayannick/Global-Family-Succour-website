from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect


def role_required(*roles):
    """Decorator requiring specific roles or super admin."""

    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def _wrapped(request, *args, **kwargs):
            user = request.user
            if user.is_super_admin:
                return view_func(request, *args, **kwargs)
            if user.role in roles:
                return view_func(request, *args, **kwargs)
            messages.error(request, 'You do not have permission to access this page.')
            raise PermissionDenied
        return _wrapped
    return decorator


def edit_required(view_func):
    """Require non-viewer role for write operations."""

    @wraps(view_func)
    @login_required
    def _wrapped(request, *args, **kwargs):
        if not request.user.can_edit():
            messages.error(request, 'Read-only access. You cannot modify content.')
            return redirect('dashboard:home')
        return view_func(request, *args, **kwargs)
    return _wrapped
