from django.views.generic import DetailView, ListView

from .models import Program


class ProgramListView(ListView):
    model = Program
    template_name = 'programs/list.html'
    context_object_name = 'programs'

    def get_queryset(self):
        return Program.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = 'Our Programs'
        ctx['meta_description'] = (
            'Mental Health and Psychosocial Support, Emergency Social Assistance, '
            'and Asset-Based Community Development programs.'
        )
        return ctx


class ProgramDetailView(DetailView):
    model = Program
    template_name = 'programs/detail.html'
    context_object_name = 'program'
    slug_field = 'slug'

    def get_queryset(self):
        return Program.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = self.object.get_meta_title()
        ctx['meta_description'] = self.object.get_meta_description()
        return ctx
