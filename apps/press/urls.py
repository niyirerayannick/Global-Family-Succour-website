from django.urls import path

from . import views

app_name = 'press'

urlpatterns = [
    path('press/', views.PressRoomView.as_view(), name='press_room'),
    path('events/', views.EventListView.as_view(), name='events'),
    path('events/<slug:slug>/', views.EventDetailView.as_view(), name='event_detail'),
    path('publications/', views.PublicationListView.as_view(), name='publications'),
    path('publications/<slug:slug>/', views.PublicationDetailView.as_view(), name='publication_detail'),
    path('annual-reports/', views.AnnualReportListView.as_view(), name='annual_reports'),
    path('annual-reports/<slug:slug>/', views.PublicationDetailView.as_view(), name='report_detail'),
]
