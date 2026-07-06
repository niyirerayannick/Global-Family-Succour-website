from django.conf import settings as django_settings

from apps.programs.models import Program
from apps.press.models import Event, Publication

from .models import SiteSetting


def site_settings(request):
    try:
        settings = SiteSetting.load()
    except Exception:
        settings = None
    try:
        events = list(Event.objects.filter(is_published=True)[:2])
        publications = list(Publication.objects.filter(is_published=True)[:2])
        nav_programs = list(Program.objects.filter(is_published=True))
    except Exception:
        events = []
        publications = []
        nav_programs = []

    footer_recent_posts = []
    for event in events:
        footer_recent_posts.append({
            'title': event.title,
            'url': event.get_absolute_url(),
            'meta': event.event_date.strftime('%d %b %Y'),
            'image': event.image.url if event.image else '',
            'type': 'Event',
        })
    for publication in publications:
        footer_recent_posts.append({
            'title': publication.title,
            'url': publication.get_absolute_url(),
            'meta': publication.get_publication_type_display(),
            'image': publication.cover_image.url if publication.cover_image else '',
            'type': 'Publication',
        })

    maintenance_forced = getattr(django_settings, 'MAINTENANCE_MODE', False)
    maintenance_active = maintenance_forced or bool(
        settings and settings.maintenance_mode
    )

    return {
        'site_settings': settings,
        'footer_recent_posts': footer_recent_posts[:3],
        'nav_programs': nav_programs,
        'maintenance_active': maintenance_active,
        'maintenance_forced': maintenance_forced,
    }
