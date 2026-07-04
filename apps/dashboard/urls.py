from django.urls import path

from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.DashboardHomeView.as_view(), name='home'),
    path('site-settings/', views.SiteSettingsView.as_view(), name='site_settings'),
    path('maintenance/toggle/', views.MaintenanceToggleView.as_view(), name='maintenance_toggle'),


    # Hero
    path('hero-slides/', views.HeroSlideListView.as_view(), name='hero_list'),
    path('hero-slides/add/', views.HeroSlideCreateView.as_view(), name='hero_create'),
    path('hero-slides/<int:pk>/edit/', views.HeroSlideUpdateView.as_view(), name='hero_edit'),
    path('hero-slides/<int:pk>/delete/', views.HeroSlideDeleteView.as_view(), name='hero_delete'),

    # Impact
    path('impact-stats/', views.ImpactStatListView.as_view(), name='impact_list'),
    path('impact-stats/add/', views.ImpactStatCreateView.as_view(), name='impact_create'),
    path('impact-stats/<int:pk>/edit/', views.ImpactStatUpdateView.as_view(), name='impact_edit'),
    path('impact-stats/<int:pk>/delete/', views.ImpactStatDeleteView.as_view(), name='impact_delete'),

    # Testimonials
    path('testimonials/', views.TestimonialListView.as_view(), name='testimonial_list'),
    path('testimonials/add/', views.TestimonialCreateView.as_view(), name='testimonial_create'),
    path('testimonials/<int:pk>/edit/', views.TestimonialUpdateView.as_view(), name='testimonial_edit'),
    path('testimonials/<int:pk>/delete/', views.TestimonialDeleteView.as_view(), name='testimonial_delete'),

    # Pages
    path('pages/', views.PageListView.as_view(), name='page_list'),
    path('pages/add/', views.PageCreateView.as_view(), name='page_create'),
    path('pages/<int:pk>/edit/', views.PageUpdateView.as_view(), name='page_edit'),
    path('pages/<int:pk>/delete/', views.PageDeleteView.as_view(), name='page_delete'),

    # Services
    path('services/', views.ServiceListView.as_view(), name='service_list'),
    path('services/add/', views.ServiceCreateView.as_view(), name='service_create'),
    path('services/<int:pk>/edit/', views.ServiceUpdateView.as_view(), name='service_edit'),
    path('services/<int:pk>/delete/', views.ServiceDeleteView.as_view(), name='service_delete'),

    # Programs
    path('programs/', views.ProgramListView.as_view(), name='program_list'),
    path('programs/add/', views.ProgramCreateView.as_view(), name='program_create'),
    path('programs/<int:pk>/edit/', views.ProgramUpdateView.as_view(), name='program_edit'),
    path('programs/<int:pk>/delete/', views.ProgramDeleteView.as_view(), name='program_delete'),

    # Projects
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('projects/add/', views.ProjectCreateView.as_view(), name='project_create'),
    path('projects/<int:pk>/edit/', views.ProjectUpdateView.as_view(), name='project_edit'),
    path('projects/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),

    # Events
    path('events/', views.EventListView.as_view(), name='event_list'),
    path('events/add/', views.EventCreateView.as_view(), name='event_create'),
    path('events/<int:pk>/edit/', views.EventUpdateView.as_view(), name='event_edit'),
    path('events/<int:pk>/delete/', views.EventDeleteView.as_view(), name='event_delete'),

    # Publications
    path('publications/', views.PublicationListView.as_view(), name='publication_list'),
    path('publications/add/', views.PublicationCreateView.as_view(), name='publication_create'),
    path('publications/<int:pk>/edit/', views.PublicationUpdateView.as_view(), name='publication_edit'),
    path('publications/<int:pk>/delete/', views.PublicationDeleteView.as_view(), name='publication_delete'),
    path('annual-reports/', views.AnnualReportListView.as_view(), name='report_list'),

    # Gallery
    path('gallery/', views.GalleryListView.as_view(), name='gallery_list'),
    path('gallery/add/', views.GalleryCreateView.as_view(), name='gallery_create'),
    path('gallery/<int:pk>/edit/', views.GalleryUpdateView.as_view(), name='gallery_edit'),
    path('gallery/<int:pk>/delete/', views.GalleryDeleteView.as_view(), name='gallery_delete'),

    # Team
    path('team/', views.TeamListView.as_view(), name='team_list'),
    path('team/add/', views.TeamCreateView.as_view(), name='team_create'),
    path('team/<int:pk>/edit/', views.TeamUpdateView.as_view(), name='team_edit'),
    path('team/<int:pk>/delete/', views.TeamDeleteView.as_view(), name='team_delete'),

    # Partners
    path('partners/', views.PartnerListView.as_view(), name='partner_list'),
    path('partners/add/', views.PartnerCreateView.as_view(), name='partner_create'),
    path('partners/<int:pk>/edit/', views.PartnerUpdateView.as_view(), name='partner_edit'),
    path('partners/<int:pk>/delete/', views.PartnerDeleteView.as_view(), name='partner_delete'),

    # Values
    path('values/', views.ValueListView.as_view(), name='value_list'),
    path('values/add/', views.ValueCreateView.as_view(), name='value_create'),
    path('values/<int:pk>/edit/', views.ValueUpdateView.as_view(), name='value_edit'),
    path('values/<int:pk>/delete/', views.ValueDeleteView.as_view(), name='value_delete'),

    # Legal
    path('legal-pages/', views.LegalPageListView.as_view(), name='legal_list'),
    path('legal-pages/add/', views.LegalPageCreateView.as_view(), name='legal_create'),
    path('legal-pages/<int:pk>/edit/', views.LegalPageUpdateView.as_view(), name='legal_edit'),
    path('legal-pages/<int:pk>/delete/', views.LegalPageDeleteView.as_view(), name='legal_delete'),

    # Help requests
    path('help-requests/', views.HelpRequestListView.as_view(), name='help_list'),
    path('help-requests/<int:pk>/', views.HelpRequestDetailView.as_view(), name='help_detail'),
    path('help-requests/export/', views.HelpRequestExportView.as_view(), name='help_export'),

    # Contact
    path('contact-messages/', views.ContactMessageListView.as_view(), name='contact_list'),
    path('contact-messages/<int:pk>/', views.ContactMessageDetailView.as_view(), name='contact_detail'),
    path('contact-messages/export/', views.ContactExportView.as_view(), name='contact_export'),

    # Applications
    path('volunteers/', views.VolunteerListView.as_view(), name='volunteer_list'),
    path('volunteers/<int:pk>/', views.VolunteerDetailView.as_view(), name='volunteer_detail'),
    path('partner-applications/', views.PartnerAppListView.as_view(), name='partner_app_list'),
    path('partner-applications/<int:pk>/', views.PartnerAppDetailView.as_view(), name='partner_app_detail'),
    path('members/', views.MemberListView.as_view(), name='member_list'),
    path('members/<int:pk>/', views.MemberDetailView.as_view(), name='member_detail'),

    # Donations
    path('donations/methods/', views.DonationMethodListView.as_view(), name='donation_method_list'),
    path('donations/methods/add/', views.DonationMethodCreateView.as_view(), name='donation_method_create'),
    path('donations/methods/<int:pk>/edit/', views.DonationMethodUpdateView.as_view(), name='donation_method_edit'),
    path('donations/methods/<int:pk>/delete/', views.DonationMethodDeleteView.as_view(), name='donation_method_delete'),
    path('donations/content/', views.DonationContentView.as_view(), name='donation_content'),
    path('donations/records/', views.DonationRecordListView.as_view(), name='donation_record_list'),
    path('donations/records/add/', views.DonationRecordCreateView.as_view(), name='donation_record_create'),
    path('donations/records/<int:pk>/edit/', views.DonationRecordUpdateView.as_view(), name='donation_record_edit'),
    path('donations/records/<int:pk>/delete/', views.DonationRecordDeleteView.as_view(), name='donation_record_delete'),

    # Jump In
    path('jump-in/', views.JumpInListView.as_view(), name='jumpin_list'),
    path('jump-in/add/', views.JumpInCreateView.as_view(), name='jumpin_create'),
    path('jump-in/<int:pk>/edit/', views.JumpInUpdateView.as_view(), name='jumpin_edit'),
    path('jump-in/<int:pk>/delete/', views.JumpInDeleteView.as_view(), name='jumpin_delete'),

    # Users
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('users/add/', views.UserCreateView.as_view(), name='user_create'),
    path('users/<int:pk>/edit/', views.UserUpdateView.as_view(), name='user_edit'),
    path('users/<int:pk>/delete/', views.UserDeleteView.as_view(), name='user_delete'),
]
