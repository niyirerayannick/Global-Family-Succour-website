from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse


class MaintenanceModeMiddleware:
    """
    Show a maintenance page to public visitors when maintenance mode is on.

    Enabled when either:
    - MAINTENANCE_MODE=True in environment / settings, or
    - SiteSetting.maintenance_mode is True in the dashboard

    Staff, superusers, and authenticated dashboard users can still browse.
    Admin, dashboard, accounts, static, and media paths are always allowed.
    """

    ALLOWED_PREFIXES = (
        '/admin/',
        '/accounts/',
        '/dashboard/',
        '/static/',
        '/media/',
        '/ckeditor5/',
    )

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if self._is_maintenance_active() and not self._is_allowed(request):
            return self._maintenance_response(request)
        return self.get_response(request)

    def _is_maintenance_active(self):
        if getattr(settings, 'MAINTENANCE_MODE', False):
            return True
        try:
            from apps.core.models import SiteSetting
            return SiteSetting.load().maintenance_mode
        except Exception:
            return False

    def _is_allowed(self, request):
        path = request.path
        if any(path.startswith(prefix) for prefix in self.ALLOWED_PREFIXES):
            return True

        user = getattr(request, 'user', None)
        if user is None or not user.is_authenticated:
            return False

        if user.is_staff or user.is_superuser:
            return True

        # Dashboard roles (custom User model)
        if hasattr(user, 'role') and user.role:
            return True

        return False

    def _maintenance_response(self, request):
        message = (
            'We are currently performing scheduled maintenance to improve your experience. '
            'Please check back shortly. Thank you for your patience.'
        )
        site = None
        try:
            from apps.core.models import SiteSetting
            site = SiteSetting.load()
            if site.maintenance_message:
                message = site.maintenance_message
        except Exception:
            pass

        context = {
            'maintenance_message': message,
            'site_settings': site,
            'login_url': reverse('accounts:login'),
        }
        response = render(request, 'maintenance.html', context, status=503)
        response['Retry-After'] = '3600'
        return response
