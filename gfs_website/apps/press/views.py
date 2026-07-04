from django.views.generic import DetailView, ListView, TemplateView

from .models import Event, Publication


class PressRoomView(TemplateView):
    template_name = 'press/press_room.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update({
            'upcoming_events': Event.objects.filter(
                is_published=True, event_type=Event.EventType.UPCOMING
            )[:6],
            'recent_events': Event.objects.filter(
                is_published=True, event_type=Event.EventType.RECENT
            )[:6],
            'publications': Publication.objects.filter(
                is_published=True
            ).exclude(publication_type=Publication.PublicationType.ANNUAL_REPORT)[:6],
            'annual_reports': Publication.objects.filter(
                is_published=True,
                publication_type=Publication.PublicationType.ANNUAL_REPORT,
            )[:6],
            'meta_title': 'Press Room',
            'meta_description': 'Events, research, publications, and annual reports from GFS.',
        })
        return ctx


class EventListView(ListView):
    model = Event
    template_name = 'press/events.html'
    context_object_name = 'events'
    paginate_by = 9

    def get_queryset(self):
        qs = Event.objects.filter(is_published=True)
        event_type = self.request.GET.get('type')
        if event_type in ('upcoming', 'recent'):
            qs = qs.filter(event_type=event_type)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = 'Events'
        ctx['meta_description'] = 'Upcoming and recent events from Global Family Succour Organization.'
        ctx['current_type'] = self.request.GET.get('type', '')
        return ctx


class EventDetailView(DetailView):
    model = Event
    template_name = 'press/event_detail.html'
    context_object_name = 'event'
    slug_field = 'slug'

    def get_queryset(self):
        return Event.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = self.object.get_meta_title()
        ctx['meta_description'] = self.object.get_meta_description()
        return ctx


class PublicationListView(ListView):
    model = Publication
    template_name = 'press/publications.html'
    context_object_name = 'publications'
    paginate_by = 9

    def get_queryset(self):
        return Publication.objects.filter(is_published=True).exclude(
            publication_type=Publication.PublicationType.ANNUAL_REPORT
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = 'Research and Publications'
        ctx['meta_description'] = 'Research articles and publications from GFS.'
        return ctx


class PublicationDetailView(DetailView):
    model = Publication
    template_name = 'press/publication_detail.html'
    context_object_name = 'publication'
    slug_field = 'slug'

    def get_queryset(self):
        return Publication.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = self.object.get_meta_title()
        ctx['meta_description'] = self.object.get_meta_description()
        return ctx


class AnnualReportListView(ListView):
    model = Publication
    template_name = 'press/annual_reports.html'
    context_object_name = 'reports'
    paginate_by = 9

    def get_queryset(self):
        return Publication.objects.filter(
            is_published=True,
            publication_type=Publication.PublicationType.ANNUAL_REPORT,
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = 'Annual Reports'
        ctx['meta_description'] = 'Annual reports from Global Family Succour Organization.'
        return ctx
