from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied


class DashboardAccessMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = 'accounts:login'

    def test_func(self):
        return self.request.user.is_authenticated and (
            self.request.user.is_staff
            or self.request.user.is_superuser
            or self.request.user.role
        )

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            raise PermissionDenied
        return super().handle_no_permission()


class EditRequiredMixin(DashboardAccessMixin):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated and not request.user.can_edit():
            raise PermissionDenied('Read-only access.')
        return super().dispatch(request, *args, **kwargs)


class ContentManagerMixin(DashboardAccessMixin):
    def test_func(self):
        if not super().test_func():
            return False
        user = self.request.user
        return user.is_super_admin or user.can_manage_content()


class SupportOfficerMixin(DashboardAccessMixin):
    def test_func(self):
        if not super().test_func():
            return False
        user = self.request.user
        return user.is_super_admin or user.can_manage_support() or user.role == user.Role.VIEWER


class DonationOfficerMixin(DashboardAccessMixin):
    def test_func(self):
        if not super().test_func():
            return False
        user = self.request.user
        return user.is_super_admin or user.can_manage_donations() or user.role == user.Role.VIEWER
