from django import forms

from .models import DonationRecord


class DonationInterestForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = DonationRecord
        fields = [
            'donor_name', 'email', 'phone', 'amount',
            'currency', 'donation_purpose', 'payment_method', 'notes',
        ]
        widgets = {
            'donor_name': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-input'}),
            'amount': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'step': '0.01'}),
            'currency': forms.Select(
                choices=[('RWF', 'RWF'), ('USD', 'USD'), ('EUR', 'EUR')],
                attrs={'class': 'form-input'},
            ),
            'donation_purpose': forms.TextInput(attrs={'class': 'form-input'}),
            'payment_method': forms.TextInput(attrs={'class': 'form-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

    def clean_website(self):
        if self.cleaned_data.get('website'):
            raise forms.ValidationError('Spam detected.')
        return ''
