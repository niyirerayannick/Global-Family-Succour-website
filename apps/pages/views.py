from django.views.generic import DetailView, TemplateView

from apps.core.models import LegalPage, SiteSetting
from apps.programs.models import Program
from apps.projects.models import Project

from .models import (
    HeroSlide,
    ImpactStat,
    Page,
    Partner,
    TeamMember,
    Value,
)


class HomeView(TemplateView):
    template_name = 'pages/home.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        try:
            settings = SiteSetting.load()
        except Exception:
            settings = SiteSetting(
                organization_name='Global Family Succour Organization',
                tagline='Restoring Families. Empowering Youth. Building Strong Communities.',
            )

        featured_projects = Project.objects.filter(is_published=True, is_featured=True)[:4]
        projects = featured_projects if featured_projects.exists() else Project.objects.filter(is_published=True)[:4]
        if projects.count() < 4:
            projects = Project.objects.filter(is_published=True)[:4]

        ctx.update({
            'hero_slides': HeroSlide.objects.filter(is_published=True),
            'site_settings': settings,
            'values': Value.objects.filter(is_published=True),
            'partners': Partner.objects.filter(is_published=True),
            'programs': Program.objects.filter(is_published=True)[:3],
            'projects': projects,
            'impact_stats': ImpactStat.objects.filter(is_published=True),
            'meta_title': settings.default_meta_title or settings.organization_name,
            'meta_description': settings.default_meta_description or settings.tagline,
        })
        return ctx


class AboutView(TemplateView):
    template_name = 'pages/about.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        page = Page.objects.filter(slug='about', is_published=True).first()
        settings = SiteSetting.load()
        about_header_slide = (
            HeroSlide.objects.filter(
                is_published=True,
                title__icontains='communit',
            )
            .exclude(image='')
            .first()
            or HeroSlide.objects.filter(is_published=True)
            .exclude(image='')
            .last()
        )
        ctx.update({
            'page': page,
            'sections': page.sections.filter(is_published=True) if page else [],
            'about_header_image': (
                page.featured_image
                if page and page.featured_image
                else about_header_slide.image if about_header_slide else None
            ),
            'values': Value.objects.filter(is_published=True),
            'team_members': TeamMember.objects.filter(is_published=True),
            'partners': Partner.objects.filter(is_published=True),
            'site_settings': settings,
            'meta_title': page.get_meta_title() if page else 'About Us',
            'meta_description': page.get_meta_description() if page else settings.tagline,
        })
        return ctx


class PageDetailView(DetailView):
    model = Page
    template_name = 'pages/page_detail.html'
    context_object_name = 'page'
    slug_field = 'slug'

    def get_queryset(self):
        return Page.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['sections'] = self.object.sections.filter(is_published=True)
        ctx['meta_title'] = self.object.get_meta_title()
        ctx['meta_description'] = self.object.get_meta_description()
        return ctx


class LegalPageView(DetailView):
    model = LegalPage
    template_name = 'pages/legal.html'
    context_object_name = 'page'
    slug_field = 'slug'

    def get_queryset(self):
        return LegalPage.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = self.object.get_meta_title()
        ctx['meta_description'] = self.object.get_meta_description()
        return ctx
