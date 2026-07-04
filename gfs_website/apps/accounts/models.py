from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        SUPER_ADMIN = 'super_admin', 'Super Admin'
        CONTENT_MANAGER = 'content_manager', 'Content Manager'
        COMMUNICATION_OFFICER = 'communication_officer', 'Communication Officer'
        SUPPORT_OFFICER = 'support_officer', 'Support Officer'
        DONATION_OFFICER = 'donation_officer', 'Donation Officer'
        VIEWER = 'viewer', 'Viewer'

    role = models.CharField(
        max_length=30,
        choices=Role.choices,
        default=Role.VIEWER,
        db_index=True,
    )
    phone = models.CharField(max_length=30, blank=True)
    photo = models.ImageField(upload_to='users/', blank=True, null=True)

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['username']

    def __str__(self):
        return self.get_full_name() or self.username

    @property
    def is_super_admin(self):
        return self.is_superuser or self.role == self.Role.SUPER_ADMIN

    def can_manage_content(self):
        return self.is_super_admin or self.role in (
            self.Role.CONTENT_MANAGER,
            self.Role.COMMUNICATION_OFFICER,
        )

    def can_manage_press(self):
        return self.is_super_admin or self.role in (
            self.Role.CONTENT_MANAGER,
            self.Role.COMMUNICATION_OFFICER,
        )

    def can_manage_support(self):
        return self.is_super_admin or self.role == self.Role.SUPPORT_OFFICER

    def can_manage_donations(self):
        return self.is_super_admin or self.role == self.Role.DONATION_OFFICER

    def can_manage_users(self):
        return self.is_super_admin

    def can_edit(self):
        return self.role != self.Role.VIEWER or self.is_superuser
