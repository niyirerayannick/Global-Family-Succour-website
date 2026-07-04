from django.contrib import admin

from .models import Project, ProjectGallery


class ProjectGalleryInline(admin.TabularInline):
    model = ProjectGallery
    extra = 0


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'is_featured', 'order', 'is_published')
    list_filter = ('status', 'is_featured', 'is_published')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'short_description')
    inlines = [ProjectGalleryInline]
