from django.contrib import admin

from .models import Event, Publication


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_type', 'event_date', 'is_featured', 'is_published')
    list_filter = ('event_type', 'is_published', 'is_featured')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'location')


@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'publication_type', 'year', 'is_published')
    list_filter = ('publication_type', 'is_published', 'year')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'author')
