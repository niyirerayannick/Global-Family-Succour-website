from django.views.generic import DetailView, TemplateView

from apps.core.models import LegalPage, SiteSetting
from apps.engagement.models import JumpInOption
from apps.press.models import Event, Publication
from apps.programs.models import Program
from apps.projects.models import Project
from apps.services.models import Service

from .models import (
    HeroSlide,
    ImpactStat,
    Page,
    Partner,
    TeamMember,
    Testimonial,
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

        upcoming_events = list(
            Event.objects.filter(is_published=True, event_type=Event.EventType.UPCOMING)[:3]
        )
        publications = list(Publication.objects.filter(is_published=True)[:4])
        news_items = []

        for event in upcoming_events:
            news_items.append({
                'title': event.title,
                'url': event.get_absolute_url(),
                'category': f'Event - {event.get_event_type_display()}',
                'badge': event.event_date.strftime('%d %b'),
                'image': event.image.url if event.image else '',
                'icon': 'calendar',
                'description': event.short_description,
            })

        for publication in publications:
            if len(news_items) >= 3:
                break
            news_items.append({
                'title': publication.title,
                'url': publication.get_absolute_url(),
                'category': publication.get_publication_type_display()
                + (f' - {publication.year}' if publication.year else ''),
                'badge': str(publication.year) if publication.year else '',
                'image': publication.cover_image.url if publication.cover_image else '',
                'icon': 'file',
                'description': publication.short_description,
            })

        featured_projects = Project.objects.filter(is_published=True, is_featured=True)[:4]
        projects = featured_projects if featured_projects.exists() else Project.objects.filter(is_published=True)[:4]
        if projects.count() < 4:
            projects = Project.objects.filter(is_published=True)[:4]

        ctx.update({
            'hero_slides': HeroSlide.objects.filter(is_published=True),
            'site_settings': settings,
            'values': Value.objects.filter(is_published=True),
            'programs': Program.objects.filter(is_published=True)[:3],
            'services': Service.objects.filter(is_published=True)[:6],
            'projects': projects,
            'impact_stats': ImpactStat.objects.filter(is_published=True),
            'upcoming_events': upcoming_events,
            'publications': publications,
            'news_items': news_items,
            'jump_in_options': JumpInOption.objects.filter(is_published=True),
            'testimonials': Testimonial.objects.filter(is_published=True)[:3],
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
        ctx.update({
            'page': page,
            'sections': page.sections.filter(is_published=True) if page else [],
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
