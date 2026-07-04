from django.contrib import admin

from .models import (
    GalleryItem,
    HeroSlide,
    ImpactStat,
    Page,
    PageSection,
    Partner,
    TeamMember,
    Testimonial,
    Value,
)


class PageSectionInline(admin.TabularInline):
    model = PageSection
    extra = 0


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'template_type', 'is_published')
    list_filter = ('is_published', 'template_type')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [PageSectionInline]


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_published')
    list_editable = ('order', 'is_published')


@admin.register(ImpactStat)
class ImpactStatAdmin(admin.ModelAdmin):
    list_display = ('label', 'number', 'suffix', 'order', 'is_published')
    list_editable = ('order', 'is_published')


@admin.register(Value)
class ValueAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_published')


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'order', 'is_published')


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_published')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'role', 'is_published', 'order')


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'order', 'is_published')
