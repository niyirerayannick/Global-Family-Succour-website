from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import TemplateView

from apps.core.utils import notify_admin

from .forms import ContactForm, HelpRequestForm, MemberForm, PartnerForm, VolunteerForm
from .models import JumpInOption


class NeedHelpView(TemplateView):
    template_name = 'engagement/need_help.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = HelpRequestForm()
        ctx['meta_title'] = 'Need Help'
        ctx['meta_description'] = (
            'Request counseling, mediation, guidance, or urgent social assistance from GFS.'
        )
        return ctx

    def post(self, request, *args, **kwargs):
        form = HelpRequestForm(request.POST)
        if form.is_valid():
            obj = form.save()
            notify_admin(
                'New Help Request',
                f'New help request from {obj.full_name} ({obj.get_help_type_display()}).',
            )
            messages.success(
                request,
                'Thank you. Your request has been received. Our team will respond with compassion and confidentiality.',
            )
            return redirect('engagement:need_help')
        return render(request, self.template_name, {
            'form': form,
            'meta_title': 'Need Help',
        })


class JumpInView(TemplateView):
    template_name = 'engagement/jump_in.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['options'] = JumpInOption.objects.filter(is_published=True)
        ctx['meta_title'] = 'Jump In'
        ctx['meta_description'] = 'Become a member, partner, volunteer, or donor with GFS.'
        return ctx


class ContactView(TemplateView):
    template_name = 'engagement/contact.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = ContactForm()
        ctx['meta_title'] = 'Contact Us'
        ctx['meta_description'] = 'Get in touch with Global Family Succour Organization.'
        return ctx

    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if form.is_valid():
            obj = form.save()
            notify_admin('New Contact Message', f'From {obj.name}: {obj.subject}')
            messages.success(request, 'Thank you for your message. We will get back to you soon.')
            return redirect('engagement:contact')
        return render(request, self.template_name, {
            'form': form,
            'meta_title': 'Contact Us',
        })


class VolunteerView(TemplateView):
    template_name = 'engagement/volunteer.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = VolunteerForm()
        ctx['meta_title'] = 'Become a Volunteer'
        return ctx

    def post(self, request, *args, **kwargs):
        form = VolunteerForm(request.POST)
        if form.is_valid():
            obj = form.save()
            notify_admin('New Volunteer Application', f'From {obj.full_name}')
            messages.success(request, 'Thank you for applying to volunteer with GFS!')
            return redirect('engagement:volunteer')
        return render(request, self.template_name, {'form': form, 'meta_title': 'Become a Volunteer'})


class PartnerView(TemplateView):
    template_name = 'engagement/partner.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = PartnerForm()
        ctx['meta_title'] = 'Become a Partner'
        return ctx

    def post(self, request, *args, **kwargs):
        form = PartnerForm(request.POST)
        if form.is_valid():
            obj = form.save()
            notify_admin('New Partner Application', f'From {obj.organization_name}')
            messages.success(request, 'Thank you for your partnership interest!')
            return redirect('engagement:partner')
        return render(request, self.template_name, {'form': form, 'meta_title': 'Become a Partner'})


class MemberView(TemplateView):
    template_name = 'engagement/member.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = MemberForm()
        ctx['meta_title'] = 'Become a Member'
        return ctx

    def post(self, request, *args, **kwargs):
        form = MemberForm(request.POST)
        if form.is_valid():
            obj = form.save()
            notify_admin('New Member Application', f'From {obj.full_name}')
            messages.success(request, 'Thank you for joining the GFS family!')
            return redirect('engagement:member')
        return render(request, self.template_name, {'form': form, 'meta_title': 'Become a Member'})
