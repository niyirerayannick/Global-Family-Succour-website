from django import forms

from .models import (
    ContactMessage,
    HelpRequest,
    MemberApplication,
    PartnerApplication,
    VolunteerApplication,
)


class HoneypotMixin:
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    def clean_website(self):
        if self.cleaned_data.get('website'):
            raise forms.ValidationError('Spam detected.')
        return ''


class ContactForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email address'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone number'}),
            'subject': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-input', 'rows': 5, 'placeholder': 'Your message'}),
        }


class HelpRequestForm(HoneypotMixin, forms.ModelForm):
    consent = forms.BooleanField(
        required=True,
        label='I consent to GFS processing my personal information confidentially.',
    )

    class Meta:
        model = HelpRequest
        fields = [
            'full_name', 'age', 'sex', 'email', 'phone', 'district',
            'help_type', 'message', 'consent',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input'}),
            'age': forms.NumberInput(attrs={'class': 'form-input', 'min': 1}),
            'sex': forms.Select(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-input'}),
            'district': forms.TextInput(attrs={'class': 'form-input'}),
            'help_type': forms.Select(attrs={'class': 'form-input'}),
            'message': forms.Textarea(attrs={'class': 'form-input', 'rows': 4}),
        }


class VolunteerForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = VolunteerApplication
        fields = [
            'full_name', 'email', 'phone', 'location',
            'skills', 'availability', 'area_of_interest', 'message',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-input'}),
            'location': forms.TextInput(attrs={'class': 'form-input'}),
            'skills': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
            'availability': forms.TextInput(attrs={'class': 'form-input'}),
            'area_of_interest': forms.TextInput(attrs={'class': 'form-input'}),
            'message': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }


class PartnerForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = PartnerApplication
        fields = [
            'organization_name', 'contact_person', 'email',
            'phone', 'partnership_type', 'message',
        ]
        widgets = {
            'organization_name': forms.TextInput(attrs={'class': 'form-input'}),
            'contact_person': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-input'}),
            'partnership_type': forms.TextInput(attrs={'class': 'form-input'}),
            'message': forms.Textarea(attrs={'class': 'form-input', 'rows': 4}),
        }


class MemberForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = MemberApplication
        fields = [
            'full_name', 'email', 'phone', 'location',
            'reason_for_joining', 'message',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-input'}),
            'location': forms.TextInput(attrs={'class': 'form-input'}),
            'reason_for_joining': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
            'message': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }
