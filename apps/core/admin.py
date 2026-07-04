from django.contrib import admin

from .models import LegalPage, SiteSetting


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('organization_name', 'email', 'phone', 'maintenance_mode', 'updated_at')
    list_filter = ('maintenance_mode',)
    fieldsets = (
        (None, {
            'fields': (
                'organization_name', 'short_name', 'organization_type', 'tagline',
                'logo', 'favicon',
            ),
        }),
        ('Contact', {
            'fields': (
                'email', 'phone', 'alternative_phone', 'address', 'map_embed_url',
            ),
        }),
        ('Social', {
            'fields': (
                'facebook', 'instagram', 'youtube', 'linkedin', 'x_twitter', 'whatsapp',
            ),
        }),
        ('Content', {
            'fields': (
                'footer_description', 'who_we_are', 'vision', 'mission',
            ),
        }),
        ('SEO', {
            'fields': (
                'default_meta_title', 'default_meta_description', 'default_meta_image',
            ),
        }),
        ('Maintenance', {
            'fields': ('maintenance_mode', 'maintenance_message'),
        }),
    )



@admin.register(LegalPage)
class LegalPageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'updated_at')
    list_filter = ('is_published',)
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title',)
