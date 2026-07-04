from django.urls import path

from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('privacy-policy/', views.LegalPageView.as_view(), {'slug': 'privacy-policy'}, name='privacy'),
    path('terms-and-conditions/', views.LegalPageView.as_view(), {'slug': 'terms-and-conditions'}, name='terms'),
    path('legal/<slug:slug>/', views.LegalPageView.as_view(), name='legal'),
    path('page/<slug:slug>/', views.PageDetailView.as_view(), name='page_detail'),
]
