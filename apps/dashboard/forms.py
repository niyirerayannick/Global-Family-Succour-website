from django import forms
from django.contrib.auth import get_user_model
from django_ckeditor_5.widgets import CKEditor5Widget

from apps.core.models import LegalPage, SiteSetting
from apps.donations.models import DonationMethod, DonationPageContent, DonationRecord
from apps.engagement.models import (
    ContactMessage,
    HelpRequest,
    JumpInOption,
    MemberApplication,
    PartnerApplication,
    VolunteerApplication,
)
from apps.pages.models import (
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
from apps.press.models import Event, Publication
from apps.programs.models import Program
from apps.projects.models import Project, ProjectGallery
from apps.services.models import Service

User = get_user_model()

INPUT = {'class': 'dash-input'}
TEXTAREA = {'class': 'dash-input', 'rows': 4}
SELECT = {'class': 'dash-input'}


class SiteSettingForm(forms.ModelForm):
    class Meta:
        model = SiteSetting
        exclude = ['created_at', 'updated_at']
        widgets = {
            'who_we_are': CKEditor5Widget(config_name='extends'),
            'footer_description': forms.Textarea(attrs=TEXTAREA),
            'vision': forms.Textarea(attrs=TEXTAREA),
            'mission': forms.Textarea(attrs=TEXTAREA),
            'default_meta_description': forms.Textarea(attrs=TEXTAREA),
            'maintenance_message': forms.Textarea(attrs=TEXTAREA),
        }
        labels = {
            'maintenance_mode': 'Enable maintenance mode',
            'maintenance_message': 'Maintenance page message',
        }



class HeroSlideForm(forms.ModelForm):
    class Meta:
        model = HeroSlide
        fields = [
            'title', 'subtitle', 'image', 'button_text', 'button_url',
            'secondary_button_text', 'secondary_button_url',
            'tertiary_button_text', 'tertiary_button_url',
            'order', 'is_published',
        ]


class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = [
            'title', 'slug', 'intro', 'content', 'featured_image',
            'template_type', 'is_published', 'meta_title', 'meta_description', 'meta_image',
        ]
        widgets = {'content': CKEditor5Widget(config_name='extends'), 'intro': forms.Textarea(attrs=TEXTAREA)}


class PageSectionForm(forms.ModelForm):
    class Meta:
        model = PageSection
        fields = [
            'page', 'title', 'subtitle', 'content', 'image',
            'button_text', 'button_url', 'order', 'is_published',
        ]
        widgets = {'content': CKEditor5Widget(config_name='extends')}


class ImpactStatForm(forms.ModelForm):
    class Meta:
        model = ImpactStat
        fields = ['label', 'number', 'suffix', 'icon', 'order', 'is_published']


class ValueForm(forms.ModelForm):
    class Meta:
        model = Value
        fields = ['title', 'description', 'icon', 'order', 'is_published']
        widgets = {'description': forms.Textarea(attrs=TEXTAREA)}


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            'title', 'slug', 'subtitle', 'short_description', 'description',
            'icon', 'image', 'call_to_action', 'order', 'is_published',
            'meta_title', 'meta_description',
        ]
        widgets = {
            'description': CKEditor5Widget(config_name='extends'),
            'short_description': forms.Textarea(attrs=TEXTAREA),
        }


class ProgramForm(forms.ModelForm):
    class Meta:
        model = Program
        fields = [
            'title', 'slug', 'short_description', 'description',
            'image', 'icon', 'order', 'is_published',
            'meta_title', 'meta_description',
        ]
        widgets = {
            'description': CKEditor5Widget(config_name='extends'),
            'short_description': forms.Textarea(attrs=TEXTAREA),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'title', 'slug', 'category', 'short_description', 'description',
            'image', 'status', 'start_date', 'end_date', 'impact_summary',
            'is_featured', 'order', 'is_published', 'meta_title', 'meta_description',
        ]
        widgets = {
            'description': CKEditor5Widget(config_name='extends'),
            'short_description': forms.Textarea(attrs=TEXTAREA),
            'impact_summary': forms.Textarea(attrs=TEXTAREA),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'dash-input'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'dash-input'}),
        }


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = [
            'title', 'slug', 'event_type', 'short_description', 'description',
            'event_date', 'start_time', 'end_time', 'location', 'image',
            'registration_link', 'is_featured', 'is_published',
            'meta_title', 'meta_description',
        ]
        widgets = {
            'description': CKEditor5Widget(config_name='extends'),
            'short_description': forms.Textarea(attrs=TEXTAREA),
            'event_date': forms.DateInput(attrs={'type': 'date', 'class': 'dash-input'}),
            'start_time': forms.TimeInput(attrs={'type': 'time', 'class': 'dash-input'}),
            'end_time': forms.TimeInput(attrs={'type': 'time', 'class': 'dash-input'}),
        }


class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = [
            'title', 'slug', 'publication_type', 'year', 'author',
            'short_description', 'description', 'cover_image', 'file',
            'is_published', 'meta_title', 'meta_description',
        ]
        widgets = {
            'description': CKEditor5Widget(config_name='extends'),
            'short_description': forms.Textarea(attrs=TEXTAREA),
        }


class TeamMemberForm(forms.ModelForm):
    class Meta:
        model = TeamMember
        fields = [
            'name', 'position', 'bio', 'photo', 'email', 'phone',
            'order', 'is_published',
        ]
        widgets = {'bio': forms.Textarea(attrs=TEXTAREA)}


class PartnerForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = ['name', 'logo', 'website', 'description', 'order', 'is_published']
        widgets = {'description': forms.Textarea(attrs=TEXTAREA)}


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = [
            'full_name', 'role', 'testimony', 'photo',
            'consent_given', 'is_published', 'order',
        ]
        widgets = {'testimony': forms.Textarea(attrs=TEXTAREA)}


class GalleryItemForm(forms.ModelForm):
    class Meta:
        model = GalleryItem
        fields = [
            'title', 'image', 'video_url', 'caption',
            'category', 'order', 'is_published',
        ]
        widgets = {'caption': forms.Textarea(attrs=TEXTAREA)}


class LegalPageForm(forms.ModelForm):
    class Meta:
        model = LegalPage
        fields = [
            'title', 'slug', 'content', 'bible_verse',
            'is_published', 'meta_title', 'meta_description',
        ]
        widgets = {
            'content': CKEditor5Widget(config_name='extends'),
            'bible_verse': forms.Textarea(attrs=TEXTAREA),
        }


class HelpRequestAdminForm(forms.ModelForm):
    class Meta:
        model = HelpRequest
        fields = ['status', 'internal_notes']
        widgets = {'internal_notes': forms.Textarea(attrs=TEXTAREA)}


class ContactMessageAdminForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['status']


class StatusUpdateForm(forms.Form):
    status = forms.ChoiceField(choices=[])


class DonationMethodForm(forms.ModelForm):
    class Meta:
        model = DonationMethod
        fields = ['title', 'method_type', 'details', 'instructions', 'is_published', 'order']
        widgets = {
            'details': forms.Textarea(attrs=TEXTAREA),
            'instructions': forms.Textarea(attrs=TEXTAREA),
        }


class DonationPageContentForm(forms.ModelForm):
    class Meta:
        model = DonationPageContent
        fields = [
            'title', 'description', 'bank_account_info',
            'mobile_money_info', 'payment_link',
        ]
        widgets = {
            'description': CKEditor5Widget(config_name='extends'),
            'bank_account_info': forms.Textarea(attrs=TEXTAREA),
            'mobile_money_info': forms.Textarea(attrs=TEXTAREA),
        }


class DonationRecordForm(forms.ModelForm):
    class Meta:
        model = DonationRecord
        fields = [
            'donor_name', 'email', 'phone', 'amount', 'currency',
            'donation_purpose', 'payment_method', 'status', 'notes',
        ]
        widgets = {'notes': forms.Textarea(attrs=TEXTAREA)}


class JumpInOptionForm(forms.ModelForm):
    class Meta:
        model = JumpInOption
        fields = [
            'title', 'description', 'button_text', 'button_url',
            'icon', 'order', 'is_published',
        ]
        widgets = {'description': forms.Textarea(attrs=TEXTAREA)}


class UserForm(forms.ModelForm):
    password = forms.CharField(required=False, widget=forms.PasswordInput(attrs=INPUT))

    class Meta:
        model = User
        fields = [
            'username', 'email', 'first_name', 'last_name',
            'role', 'phone', 'is_active', 'is_staff',
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('password')
        if password:
            user.set_password(password)
        if commit:
            user.save()
        return user
