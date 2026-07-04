from django.views.generic import DetailView, ListView

from .models import Project


class ProjectListView(ListView):
    model = Project
    template_name = 'projects/list.html'
    context_object_name = 'projects'
    paginate_by = 9

    def get_queryset(self):
        qs = Project.objects.filter(is_published=True)
        status = self.request.GET.get('status')
        if status:
            qs = qs.filter(status=status)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = 'Our Projects'
        ctx['meta_description'] = 'Featured projects empowering families and communities.'
        ctx['current_status'] = self.request.GET.get('status', '')
        return ctx


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'projects/detail.html'
    context_object_name = 'project'
    slug_field = 'slug'

    def get_queryset(self):
        return Project.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['meta_title'] = self.object.get_meta_title()
        ctx['meta_description'] = self.object.get_meta_description()
        ctx['gallery'] = self.object.gallery.all()
        return ctx
