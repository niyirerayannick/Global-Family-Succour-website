from django.contrib import admin

from .models import DonationCategory, DonationMethod, DonationPageContent, DonationRecord


@admin.register(DonationPageContent)
class DonationPageContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'updated_at')


@admin.register(DonationMethod)
class DonationMethodAdmin(admin.ModelAdmin):
    list_display = ('title', 'method_type', 'order', 'is_published')


@admin.register(DonationCategory)
class DonationCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_published')


@admin.register(DonationRecord)
class DonationRecordAdmin(admin.ModelAdmin):
    list_display = ('donor_name', 'amount', 'currency', 'status', 'created_at')
    list_filter = ('status', 'currency')
    search_fields = ('donor_name', 'email', 'phone')
