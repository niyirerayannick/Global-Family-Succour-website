from django.contrib import admin

from .models import (
    ContactMessage,
    HelpRequest,
    JumpInOption,
    MemberApplication,
    PartnerApplication,
    VolunteerApplication,
)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('name', 'email', 'subject')


@admin.register(HelpRequest)
class HelpRequestAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'help_type', 'phone', 'status', 'created_at')
    list_filter = ('status', 'help_type')
    search_fields = ('full_name', 'email', 'phone', 'district')


@admin.register(VolunteerApplication)
class VolunteerApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'status', 'created_at')
    list_filter = ('status',)


@admin.register(PartnerApplication)
class PartnerApplicationAdmin(admin.ModelAdmin):
    list_display = ('organization_name', 'contact_person', 'status', 'created_at')
    list_filter = ('status',)


@admin.register(MemberApplication)
class MemberApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'status', 'created_at')
    list_filter = ('status',)


@admin.register(JumpInOption)
class JumpInOptionAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_published')
