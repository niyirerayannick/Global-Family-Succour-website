from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import TemplateView

from apps.core.utils import notify_admin

from .forms import DonationInterestForm
from .models import DonationCategory, DonationMethod, DonationPageContent


class DonateView(TemplateView):
    template_name = 'donations/donate.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        content = DonationPageContent.load()
        initial = {}
        amount = self.request.GET.get('amount')
        if amount:
            initial['amount'] = amount
        ctx.update({
            'content': content,
            'methods': DonationMethod.objects.filter(is_published=True),
            'categories': DonationCategory.objects.filter(is_published=True),
            'form': DonationInterestForm(initial=initial),
            'meta_title': content.title or 'Donate',
            'meta_description': 'Support GFS programs and services for families in need.',
        })
        return ctx


    def post(self, request, *args, **kwargs):
        form = DonationInterestForm(request.POST)
        content = DonationPageContent.load()
        if form.is_valid():
            obj = form.save()
            notify_admin(
                'New Donation Interest',
                f'{obj.donor_name} – {obj.amount} {obj.currency}',
            )
            messages.success(
                request,
                'Thank you for your generous interest in supporting GFS. We will follow up shortly.',
            )
            return redirect('donations:donate')
        return render(request, self.template_name, {
            'form': form,
            'content': content,
            'methods': DonationMethod.objects.filter(is_published=True),
            'categories': DonationCategory.objects.filter(is_published=True),
            'meta_title': 'Donate',
        })
