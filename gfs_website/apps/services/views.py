from django.views.generic import DetailView, ListView

from .models import Service


class ServiceListView(ListView):
    model = Service
    template_name = 'services/list.html'
    context_object_name = 'services'

    def get_queryset(self):
        return Service.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = 'Our Services'
        ctx['meta_description'] = (
            'Premarital counseling, youth counseling, marriage therapy, '
            'parenting guidance, and family mediation.'
        )
        return ctx


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'services/detail.html'
    context_object_name = 'service'
    slug_field = 'slug'

    def get_queryset(self):
        return Service.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = self.object.get_meta_title()
        ctx['meta_description'] = self.object.get_meta_description()
        ctx['related'] = Service.objects.filter(is_published=True).exclude(pk=self.object.pk)[:3]
        return ctx
