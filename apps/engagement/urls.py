from django.urls import path

from . import views

app_name = 'engagement'

urlpatterns = [
    path('need-help/', views.NeedHelpView.as_view(), name='need_help'),
    path('jump-in/', views.JumpInView.as_view(), name='jump_in'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('volunteer/', views.VolunteerView.as_view(), name='volunteer'),
    path('partner/', views.PartnerView.as_view(), name='partner'),
    path('member/', views.MemberView.as_view(), name='member'),
]
