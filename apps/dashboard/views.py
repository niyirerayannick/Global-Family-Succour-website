import csv

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from apps.core.models import LegalPage, SiteSetting
from apps.donations.models import DonationMethod, DonationPageContent, DonationRecord
from apps.engagement.models import (
    ContactMessage,
    HelpRequest,
    JumpInOption,
    MemberApplication,
    PartnerApplication,
    StatusChoices,
    VolunteerApplication,
)
from apps.pages.models import (
    GalleryItem,
    HeroSlide,
    ImpactStat,
    Page,
    Partner,
    TeamMember,
    Testimonial,
    Value,
)
from apps.press.models import Event, Publication
from apps.programs.models import Program
from apps.projects.models import Project
from apps.services.models import Service

from .forms import (
    ContactMessageAdminForm,
    DonationMethodForm,
    DonationPageContentForm,
    DonationRecordForm,
    EventForm,
    GalleryItemForm,
    HelpRequestAdminForm,
    HeroSlideForm,
    ImpactStatForm,
    JumpInOptionForm,
    LegalPageForm,
    PageForm,
    PartnerForm,
    ProgramForm,
    ProjectForm,
    PublicationForm,
    ServiceForm,
    SiteSettingForm,
    TeamMemberForm,
    TestimonialForm,
    UserForm,
    ValueForm,
)
from .mixins import DashboardAccessMixin, EditRequiredMixin

User = get_user_model()


class DashboardHomeView(DashboardAccessMixin, TemplateView):
    template_name = 'dashboard/home.html'

    def get_context_data(self, **kwargs):
        from django.conf import settings as django_settings

        ctx = super().get_context_data(**kwargs)
        site = SiteSetting.load()
        ctx['page_title'] = 'Dashboard'
        ctx['maintenance_mode'] = site.maintenance_mode
        ctx['maintenance_forced'] = getattr(django_settings, 'MAINTENANCE_MODE', False)
        ctx['stats'] = {
            'help_requests': HelpRequest.objects.count(),
            'new_help_requests': HelpRequest.objects.filter(status=StatusChoices.NEW).count(),
            'contact_messages': ContactMessage.objects.count(),
            'volunteers': VolunteerApplication.objects.count(),
            'partners': PartnerApplication.objects.count(),
            'members': MemberApplication.objects.count(),
            'donations': DonationRecord.objects.count(),
            'projects': Project.objects.filter(is_published=True).count(),
            'upcoming_events': Event.objects.filter(
                is_published=True, event_type=Event.EventType.UPCOMING
            ).count(),
            'publications': Publication.objects.filter(is_published=True).count(),
        }
        ctx['recent_help'] = HelpRequest.objects.all()[:5]
        ctx['recent_messages'] = ContactMessage.objects.all()[:5]
        return ctx


class MaintenanceToggleView(EditRequiredMixin, View):
    """Quick toggle for maintenance mode from the dashboard."""

    def post(self, request):
        from django.conf import settings as django_settings

        if getattr(django_settings, 'MAINTENANCE_MODE', False):
            messages.error(
                request,
                'Maintenance mode is forced on by the server environment (MAINTENANCE_MODE=True). '
                'Update your .env file to turn it off.',
            )
            return redirect('dashboard:home')

        site = SiteSetting.load()
        site.maintenance_mode = not site.maintenance_mode
        site.save(update_fields=['maintenance_mode', 'updated_at'])
        if site.maintenance_mode:
            messages.warning(
                request,
                'Maintenance mode is ON. Public visitors will see the maintenance page. '
                'Staff and dashboard users can still access the site.',
            )
        else:
            messages.success(request, 'Maintenance mode is OFF. The public website is live again.')
        return redirect(request.META.get('HTTP_REFERER') or 'dashboard:home')



# ---- Generic CRUD helpers ----

class DashboardListView(DashboardAccessMixin, ListView):
    paginate_by = 20
    template_name = 'dashboard/generic_list.html'
    search_fields = []
    status_field = None

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        if q and self.search_fields:
            query = Q()
            for field in self.search_fields:
                query |= Q(**{f'{field}__icontains': q})
            qs = qs.filter(query)
        status = self.request.GET.get('status')
        if status and self.status_field:
            qs = qs.filter(**{self.status_field: status})
        published = self.request.GET.get('published')
        if published == '1':
            qs = qs.filter(is_published=True)
        elif published == '0':
            qs = qs.filter(is_published=False)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q'] = self.request.GET.get('q', '')
        ctx['status'] = self.request.GET.get('status', '')
        ctx['published'] = self.request.GET.get('published', '')
        ctx['page_title'] = getattr(self, 'page_title', self.model._meta.verbose_name_plural)
        ctx['create_url'] = getattr(self, 'create_url', None)
        ctx['columns'] = getattr(self, 'columns', [])
        ctx['status_choices'] = getattr(self, 'status_choices', None)
        ctx['has_publish'] = hasattr(self.model, 'is_published')
        url_name = self.request.resolver_match.url_name or ''
        base = url_name.replace('_list', '')
        if getattr(self, 'is_submission_list', False):
            ctx['detail_url_name'] = f'dashboard:{base}_detail'
            ctx['edit_url_name'] = None
            ctx['delete_url_name'] = None
        else:
            ctx['detail_url_name'] = None
            ctx['edit_url_name'] = f'dashboard:{base}_edit'
            ctx['delete_url_name'] = f'dashboard:{base}_delete'
        return ctx

    def get_template_names(self):
        if self.request.htmx:
            return ['dashboard/partials/table_rows.html']
        return [self.template_name]


class DashboardCreateView(EditRequiredMixin, CreateView):
    template_name = 'dashboard/generic_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Created successfully.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = f'Add {self.model._meta.verbose_name}'
        ctx['list_url'] = self.success_url
        return ctx


class DashboardUpdateView(EditRequiredMixin, UpdateView):
    template_name = 'dashboard/generic_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Updated successfully.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = f'Edit {self.model._meta.verbose_name}'
        ctx['list_url'] = self.success_url
        return ctx


class DashboardDeleteView(EditRequiredMixin, DeleteView):
    template_name = 'dashboard/generic_confirm_delete.html'

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Deleted successfully.')
        return super().delete(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = f'Delete {self.model._meta.verbose_name}'
        ctx['list_url'] = self.success_url
        return ctx


class TogglePublishView(EditRequiredMixin, View):
    model = None

    def post(self, request, pk):
        obj = get_object_or_404(self.model, pk=pk)
        obj.is_published = not obj.is_published
        obj.save(update_fields=['is_published', 'updated_at'] if hasattr(obj, 'updated_at') else ['is_published'])
        if request.htmx:
            return render(request, 'dashboard/partials/publish_badge.html', {'object': obj})
        messages.success(request, 'Publish status updated.')
        return redirect(request.META.get('HTTP_REFERER', 'dashboard:home'))


# ---- Site Settings ----

class SiteSettingsView(EditRequiredMixin, UpdateView):
    model = SiteSetting
    form_class = SiteSettingForm
    template_name = 'dashboard/generic_form.html'
    success_url = reverse_lazy('dashboard:site_settings')

    def get_object(self):
        return SiteSetting.load()

    def form_valid(self, form):
        messages.success(self.request, 'Site settings saved.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Site Settings'
        ctx['list_url'] = reverse_lazy('dashboard:home')
        return ctx


# ---- Hero Slides ----

class HeroSlideListView(DashboardListView):
    model = HeroSlide
    page_title = 'Hero Slides'
    create_url = reverse_lazy('dashboard:hero_create')
    search_fields = ['title', 'subtitle']
    columns = [
        ('title', 'Title'),
        ('order', 'Order'),
        ('is_published', 'Published'),
    ]


class HeroSlideCreateView(DashboardCreateView):
    model = HeroSlide
    form_class = HeroSlideForm
    success_url = reverse_lazy('dashboard:hero_list')


class HeroSlideUpdateView(DashboardUpdateView):
    model = HeroSlide
    form_class = HeroSlideForm
    success_url = reverse_lazy('dashboard:hero_list')


class HeroSlideDeleteView(DashboardDeleteView):
    model = HeroSlide
    success_url = reverse_lazy('dashboard:hero_list')


# ---- Impact Stats ----

class ImpactStatListView(DashboardListView):
    model = ImpactStat
    page_title = 'Impact Stats'
    create_url = reverse_lazy('dashboard:impact_create')
    search_fields = ['label']
    columns = [('label', 'Label'), ('number', 'Number'), ('order', 'Order'), ('is_published', 'Published')]


class ImpactStatCreateView(DashboardCreateView):
    model = ImpactStat
    form_class = ImpactStatForm
    success_url = reverse_lazy('dashboard:impact_list')


class ImpactStatUpdateView(DashboardUpdateView):
    model = ImpactStat
    form_class = ImpactStatForm
    success_url = reverse_lazy('dashboard:impact_list')


class ImpactStatDeleteView(DashboardDeleteView):
    model = ImpactStat
    success_url = reverse_lazy('dashboard:impact_list')


# ---- Testimonials ----

class TestimonialListView(DashboardListView):
    model = Testimonial
    page_title = 'Testimonials'
    create_url = reverse_lazy('dashboard:testimonial_create')
    search_fields = ['full_name', 'testimony']
    columns = [('full_name', 'Name'), ('role', 'Role'), ('is_published', 'Published')]


class TestimonialCreateView(DashboardCreateView):
    model = Testimonial
    form_class = TestimonialForm
    success_url = reverse_lazy('dashboard:testimonial_list')


class TestimonialUpdateView(DashboardUpdateView):
    model = Testimonial
    form_class = TestimonialForm
    success_url = reverse_lazy('dashboard:testimonial_list')


class TestimonialDeleteView(DashboardDeleteView):
    model = Testimonial
    success_url = reverse_lazy('dashboard:testimonial_list')


# ---- Pages ----

class PageListView(DashboardListView):
    model = Page
    page_title = 'Pages'
    create_url = reverse_lazy('dashboard:page_create')
    search_fields = ['title', 'slug']
    columns = [('title', 'Title'), ('slug', 'Slug'), ('template_type', 'Template'), ('is_published', 'Published')]


class PageCreateView(DashboardCreateView):
    model = Page
    form_class = PageForm
    success_url = reverse_lazy('dashboard:page_list')


class PageUpdateView(DashboardUpdateView):
    model = Page
    form_class = PageForm
    success_url = reverse_lazy('dashboard:page_list')


class PageDeleteView(DashboardDeleteView):
    model = Page
    success_url = reverse_lazy('dashboard:page_list')


# ---- Services ----

class ServiceListView(DashboardListView):
    model = Service
    page_title = 'Services'
    create_url = reverse_lazy('dashboard:service_create')
    search_fields = ['title', 'short_description']
    columns = [('title', 'Title'), ('order', 'Order'), ('is_published', 'Published')]


class ServiceCreateView(DashboardCreateView):
    model = Service
    form_class = ServiceForm
    success_url = reverse_lazy('dashboard:service_list')


class ServiceUpdateView(DashboardUpdateView):
    model = Service
    form_class = ServiceForm
    success_url = reverse_lazy('dashboard:service_list')


class ServiceDeleteView(DashboardDeleteView):
    model = Service
    success_url = reverse_lazy('dashboard:service_list')


# ---- Programs ----

class ProgramListView(DashboardListView):
    model = Program
    page_title = 'Programs'
    create_url = reverse_lazy('dashboard:program_create')
    search_fields = ['title', 'short_description']
    columns = [('title', 'Title'), ('order', 'Order'), ('is_published', 'Published')]


class ProgramCreateView(DashboardCreateView):
    model = Program
    form_class = ProgramForm
    success_url = reverse_lazy('dashboard:program_list')


class ProgramUpdateView(DashboardUpdateView):
    model = Program
    form_class = ProgramForm
    success_url = reverse_lazy('dashboard:program_list')


class ProgramDeleteView(DashboardDeleteView):
    model = Program
    success_url = reverse_lazy('dashboard:program_list')


# ---- Projects ----

class ProjectListView(DashboardListView):
    model = Project
    page_title = 'Projects'
    create_url = reverse_lazy('dashboard:project_create')
    search_fields = ['title', 'short_description']
    status_field = 'status'
    status_choices = Project.Status.choices
    columns = [('title', 'Title'), ('status', 'Status'), ('is_featured', 'Featured'), ('is_published', 'Published')]


class ProjectCreateView(DashboardCreateView):
    model = Project
    form_class = ProjectForm
    success_url = reverse_lazy('dashboard:project_list')


class ProjectUpdateView(DashboardUpdateView):
    model = Project
    form_class = ProjectForm
    success_url = reverse_lazy('dashboard:project_list')


class ProjectDeleteView(DashboardDeleteView):
    model = Project
    success_url = reverse_lazy('dashboard:project_list')


# ---- Events ----

class EventListView(DashboardListView):
    model = Event
    page_title = 'Events'
    create_url = reverse_lazy('dashboard:event_create')
    search_fields = ['title', 'location']
    status_field = 'event_type'
    status_choices = Event.EventType.choices
    columns = [('title', 'Title'), ('event_type', 'Type'), ('event_date', 'Date'), ('is_published', 'Published')]


class EventCreateView(DashboardCreateView):
    model = Event
    form_class = EventForm
    success_url = reverse_lazy('dashboard:event_list')


class EventUpdateView(DashboardUpdateView):
    model = Event
    form_class = EventForm
    success_url = reverse_lazy('dashboard:event_list')


class EventDeleteView(DashboardDeleteView):
    model = Event
    success_url = reverse_lazy('dashboard:event_list')


# ---- Publications ----

class PublicationListView(DashboardListView):
    model = Publication
    page_title = 'Publications'
    create_url = reverse_lazy('dashboard:publication_create')
    search_fields = ['title', 'author']
    status_field = 'publication_type'
    status_choices = Publication.PublicationType.choices
    columns = [('title', 'Title'), ('publication_type', 'Type'), ('year', 'Year'), ('is_published', 'Published')]


class PublicationCreateView(DashboardCreateView):
    model = Publication
    form_class = PublicationForm
    success_url = reverse_lazy('dashboard:publication_list')


class PublicationUpdateView(DashboardUpdateView):
    model = Publication
    form_class = PublicationForm
    success_url = reverse_lazy('dashboard:publication_list')


class PublicationDeleteView(DashboardDeleteView):
    model = Publication
    success_url = reverse_lazy('dashboard:publication_list')


class AnnualReportListView(PublicationListView):
    page_title = 'Annual Reports'
    create_url = reverse_lazy('dashboard:publication_create')

    def get_queryset(self):
        return super().get_queryset().filter(
            publication_type=Publication.PublicationType.ANNUAL_REPORT
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['edit_url_name'] = 'dashboard:publication_edit'
        ctx['delete_url_name'] = 'dashboard:publication_delete'
        return ctx



# ---- Gallery ----

class GalleryListView(DashboardListView):
    model = GalleryItem
    page_title = 'Gallery'
    create_url = reverse_lazy('dashboard:gallery_create')
    search_fields = ['title', 'category']
    columns = [('title', 'Title'), ('category', 'Category'), ('is_published', 'Published')]


class GalleryCreateView(DashboardCreateView):
    model = GalleryItem
    form_class = GalleryItemForm
    success_url = reverse_lazy('dashboard:gallery_list')


class GalleryUpdateView(DashboardUpdateView):
    model = GalleryItem
    form_class = GalleryItemForm
    success_url = reverse_lazy('dashboard:gallery_list')


class GalleryDeleteView(DashboardDeleteView):
    model = GalleryItem
    success_url = reverse_lazy('dashboard:gallery_list')


# ---- Team ----

class TeamListView(DashboardListView):
    model = TeamMember
    page_title = 'Team Members'
    create_url = reverse_lazy('dashboard:team_create')
    search_fields = ['name', 'position']
    columns = [('name', 'Name'), ('position', 'Position'), ('is_published', 'Published')]


class TeamCreateView(DashboardCreateView):
    model = TeamMember
    form_class = TeamMemberForm
    success_url = reverse_lazy('dashboard:team_list')


class TeamUpdateView(DashboardUpdateView):
    model = TeamMember
    form_class = TeamMemberForm
    success_url = reverse_lazy('dashboard:team_list')


class TeamDeleteView(DashboardDeleteView):
    model = TeamMember
    success_url = reverse_lazy('dashboard:team_list')


# ---- Partners ----

class PartnerListView(DashboardListView):
    model = Partner
    page_title = 'Partners'
    create_url = reverse_lazy('dashboard:partner_create')
    search_fields = ['name']
    columns = [('name', 'Name'), ('is_published', 'Published')]


class PartnerCreateView(DashboardCreateView):
    model = Partner
    form_class = PartnerForm
    success_url = reverse_lazy('dashboard:partner_list')


class PartnerUpdateView(DashboardUpdateView):
    model = Partner
    form_class = PartnerForm
    success_url = reverse_lazy('dashboard:partner_list')


class PartnerDeleteView(DashboardDeleteView):
    model = Partner
    success_url = reverse_lazy('dashboard:partner_list')


# ---- Values ----

class ValueListView(DashboardListView):
    model = Value
    page_title = 'Values'
    create_url = reverse_lazy('dashboard:value_create')
    search_fields = ['title']
    columns = [('title', 'Title'), ('order', 'Order'), ('is_published', 'Published')]


class ValueCreateView(DashboardCreateView):
    model = Value
    form_class = ValueForm
    success_url = reverse_lazy('dashboard:value_list')


class ValueUpdateView(DashboardUpdateView):
    model = Value
    form_class = ValueForm
    success_url = reverse_lazy('dashboard:value_list')


class ValueDeleteView(DashboardDeleteView):
    model = Value
    success_url = reverse_lazy('dashboard:value_list')


# ---- Legal Pages ----

class LegalPageListView(DashboardListView):
    model = LegalPage
    page_title = 'Legal Pages'
    create_url = reverse_lazy('dashboard:legal_create')
    search_fields = ['title', 'slug']
    columns = [('title', 'Title'), ('slug', 'Slug'), ('is_published', 'Published')]


class LegalPageCreateView(DashboardCreateView):
    model = LegalPage
    form_class = LegalPageForm
    success_url = reverse_lazy('dashboard:legal_list')


class LegalPageUpdateView(DashboardUpdateView):
    model = LegalPage
    form_class = LegalPageForm
    success_url = reverse_lazy('dashboard:legal_list')


class LegalPageDeleteView(DashboardDeleteView):
    model = LegalPage
    success_url = reverse_lazy('dashboard:legal_list')


# ---- Help Requests ----

class HelpRequestListView(DashboardListView):
    model = HelpRequest
    page_title = 'Need Help Requests'
    search_fields = ['full_name', 'email', 'phone', 'district']
    status_field = 'status'
    status_choices = StatusChoices.choices
    is_submission_list = True
    columns = [
        ('full_name', 'Name'), ('help_type', 'Type'),
        ('phone', 'Phone'), ('status', 'Status'), ('created_at', 'Date'),
    ]
    template_name = 'dashboard/submissions_list.html'


class HelpRequestDetailView(DashboardAccessMixin, UpdateView):
    model = HelpRequest
    form_class = HelpRequestAdminForm
    template_name = 'dashboard/submission_detail.html'
    success_url = reverse_lazy('dashboard:help_list')

    def form_valid(self, form):
        messages.success(self.request, 'Help request updated.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Help Request'
        ctx['list_url'] = reverse_lazy('dashboard:help_list')
        return ctx


class HelpRequestExportView(DashboardAccessMixin, View):
    def get(self, request):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="help_requests.csv"'
        writer = csv.writer(response)
        writer.writerow([
            'Full Name', 'Age', 'Sex', 'Email', 'Phone', 'District',
            'Help Type', 'Message', 'Status', 'Internal Notes', 'Created',
        ])
        qs = HelpRequest.objects.all()
        status = request.GET.get('status')
        if status:
            qs = qs.filter(status=status)
        for obj in qs:
            writer.writerow([
                obj.full_name, obj.age, obj.get_sex_display(), obj.email,
                obj.phone, obj.district, obj.get_help_type_display(),
                obj.message, obj.get_status_display(), obj.internal_notes,
                obj.created_at.isoformat(),
            ])
        return response


# ---- Contact Messages ----

class ContactMessageListView(DashboardListView):
    model = ContactMessage
    page_title = 'Contact Messages'
    search_fields = ['name', 'email', 'subject']
    status_field = 'status'
    status_choices = ContactMessage._meta.get_field('status').choices
    is_submission_list = True
    columns = [
        ('name', 'Name'), ('email', 'Email'), ('subject', 'Subject'),
        ('status', 'Status'), ('created_at', 'Date'),
    ]
    template_name = 'dashboard/submissions_list.html'


class ContactMessageDetailView(DashboardAccessMixin, UpdateView):
    model = ContactMessage
    form_class = ContactMessageAdminForm
    template_name = 'dashboard/submission_detail.html'
    success_url = reverse_lazy('dashboard:contact_list')

    def form_valid(self, form):
        messages.success(self.request, 'Message updated.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Contact Message'
        ctx['list_url'] = reverse_lazy('dashboard:contact_list')
        return ctx


class ContactExportView(DashboardAccessMixin, View):
    def get(self, request):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="contact_messages.csv"'
        writer = csv.writer(response)
        writer.writerow(['Name', 'Email', 'Phone', 'Subject', 'Message', 'Status', 'Created'])
        for obj in ContactMessage.objects.all():
            writer.writerow([
                obj.name, obj.email, obj.phone, obj.subject,
                obj.message, obj.get_status_display(), obj.created_at.isoformat(),
            ])
        return response


# ---- Applications ----

class VolunteerListView(DashboardListView):
    model = VolunteerApplication
    page_title = 'Volunteer Applications'
    search_fields = ['full_name', 'email']
    status_field = 'status'
    status_choices = StatusChoices.choices
    is_submission_list = True
    columns = [('full_name', 'Name'), ('email', 'Email'), ('status', 'Status'), ('created_at', 'Date')]
    template_name = 'dashboard/submissions_list.html'


class VolunteerDetailView(DashboardAccessMixin, DetailView):
    model = VolunteerApplication
    template_name = 'dashboard/submission_detail.html'
    context_object_name = 'object'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Volunteer Application'
        ctx['list_url'] = reverse_lazy('dashboard:volunteer_list')
        ctx['read_only'] = True
        return ctx

    def post(self, request, *args, **kwargs):
        obj = self.get_object()
        status = request.POST.get('status')
        if status in dict(StatusChoices.choices):
            obj.status = status
            obj.save(update_fields=['status', 'updated_at'])
            messages.success(request, 'Status updated.')
        return redirect('dashboard:volunteer_detail', pk=obj.pk)


class PartnerAppListView(DashboardListView):
    model = PartnerApplication
    page_title = 'Partner Applications'
    search_fields = ['organization_name', 'contact_person', 'email']
    status_field = 'status'
    status_choices = StatusChoices.choices
    is_submission_list = True
    columns = [
        ('organization_name', 'Organization'), ('contact_person', 'Contact'),
        ('status', 'Status'), ('created_at', 'Date'),
    ]
    template_name = 'dashboard/submissions_list.html'


class PartnerAppDetailView(DashboardAccessMixin, DetailView):
    model = PartnerApplication
    template_name = 'dashboard/submission_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Partner Application'
        ctx['list_url'] = reverse_lazy('dashboard:partner_app_list')
        ctx['read_only'] = True
        return ctx

    def post(self, request, *args, **kwargs):
        obj = self.get_object()
        status = request.POST.get('status')
        if status in dict(StatusChoices.choices):
            obj.status = status
            obj.save(update_fields=['status', 'updated_at'])
            messages.success(request, 'Status updated.')
        return redirect('dashboard:partner_app_detail', pk=obj.pk)


class MemberListView(DashboardListView):
    model = MemberApplication
    page_title = 'Member Applications'
    search_fields = ['full_name', 'email']
    status_field = 'status'
    status_choices = StatusChoices.choices
    is_submission_list = True
    columns = [('full_name', 'Name'), ('email', 'Email'), ('status', 'Status'), ('created_at', 'Date')]
    template_name = 'dashboard/submissions_list.html'


class MemberDetailView(DashboardAccessMixin, DetailView):
    model = MemberApplication
    template_name = 'dashboard/submission_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Member Application'
        ctx['list_url'] = reverse_lazy('dashboard:member_list')
        ctx['read_only'] = True
        return ctx

    def post(self, request, *args, **kwargs):
        obj = self.get_object()
        status = request.POST.get('status')
        if status in dict(StatusChoices.choices):
            obj.status = status
            obj.save(update_fields=['status', 'updated_at'])
            messages.success(request, 'Status updated.')
        return redirect('dashboard:member_detail', pk=obj.pk)


# ---- Donations ----

class DonationMethodListView(DashboardListView):
    model = DonationMethod
    page_title = 'Donation Methods'
    create_url = reverse_lazy('dashboard:donation_method_create')
    search_fields = ['title']
    columns = [('title', 'Title'), ('method_type', 'Type'), ('is_published', 'Published')]


class DonationMethodCreateView(DashboardCreateView):
    model = DonationMethod
    form_class = DonationMethodForm
    success_url = reverse_lazy('dashboard:donation_method_list')


class DonationMethodUpdateView(DashboardUpdateView):
    model = DonationMethod
    form_class = DonationMethodForm
    success_url = reverse_lazy('dashboard:donation_method_list')


class DonationMethodDeleteView(DashboardDeleteView):
    model = DonationMethod
    success_url = reverse_lazy('dashboard:donation_method_list')


class DonationContentView(EditRequiredMixin, UpdateView):
    model = DonationPageContent
    form_class = DonationPageContentForm
    template_name = 'dashboard/generic_form.html'
    success_url = reverse_lazy('dashboard:donation_content')

    def get_object(self):
        return DonationPageContent.load()

    def form_valid(self, form):
        messages.success(self.request, 'Donation page content saved.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Donation Page Content'
        ctx['list_url'] = reverse_lazy('dashboard:donation_record_list')
        return ctx


class DonationRecordListView(DashboardListView):
    model = DonationRecord
    page_title = 'Donation Records'
    create_url = reverse_lazy('dashboard:donation_record_create')
    search_fields = ['donor_name', 'email', 'phone']
    status_field = 'status'
    status_choices = DonationRecord.Status.choices
    columns = [
        ('donor_name', 'Donor'), ('amount', 'Amount'), ('currency', 'Currency'),
        ('status', 'Status'), ('created_at', 'Date'),
    ]


class DonationRecordCreateView(DashboardCreateView):
    model = DonationRecord
    form_class = DonationRecordForm
    success_url = reverse_lazy('dashboard:donation_record_list')


class DonationRecordUpdateView(DashboardUpdateView):
    model = DonationRecord
    form_class = DonationRecordForm
    success_url = reverse_lazy('dashboard:donation_record_list')


class DonationRecordDeleteView(DashboardDeleteView):
    model = DonationRecord
    success_url = reverse_lazy('dashboard:donation_record_list')


# ---- Jump In Options ----

class JumpInListView(DashboardListView):
    model = JumpInOption
    page_title = 'Jump In Options'
    create_url = reverse_lazy('dashboard:jumpin_create')
    search_fields = ['title']
    columns = [('title', 'Title'), ('order', 'Order'), ('is_published', 'Published')]


class JumpInCreateView(DashboardCreateView):
    model = JumpInOption
    form_class = JumpInOptionForm
    success_url = reverse_lazy('dashboard:jumpin_list')


class JumpInUpdateView(DashboardUpdateView):
    model = JumpInOption
    form_class = JumpInOptionForm
    success_url = reverse_lazy('dashboard:jumpin_list')


class JumpInDeleteView(DashboardDeleteView):
    model = JumpInOption
    success_url = reverse_lazy('dashboard:jumpin_list')


# ---- Users ----

class UserListView(DashboardListView):
    model = User
    page_title = 'Users and Roles'
    create_url = reverse_lazy('dashboard:user_create')
    search_fields = ['username', 'email', 'first_name', 'last_name']
    columns = [('username', 'Username'), ('email', 'Email'), ('role', 'Role'), ('is_active', 'Active')]

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_super_admin:
            messages.error(request, 'Only Super Admins can manage users.')
            return redirect('dashboard:home')
        return super().dispatch(request, *args, **kwargs)


class UserCreateView(DashboardCreateView):
    model = User
    form_class = UserForm
    success_url = reverse_lazy('dashboard:user_list')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_super_admin:
            return redirect('dashboard:home')
        return super().dispatch(request, *args, **kwargs)


class UserUpdateView(DashboardUpdateView):
    model = User
    form_class = UserForm
    success_url = reverse_lazy('dashboard:user_list')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_super_admin:
            return redirect('dashboard:home')
        return super().dispatch(request, *args, **kwargs)


class UserDeleteView(DashboardDeleteView):
    model = User
    success_url = reverse_lazy('dashboard:user_list')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_super_admin:
            return redirect('dashboard:home')
        return super().dispatch(request, *args, **kwargs)
