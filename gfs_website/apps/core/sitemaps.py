from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.pages.models import Page
from apps.press.models import Event, Publication
from apps.programs.models import Program
from apps.projects.models import Project
from apps.services.models import Service


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return [
            'pages:home',
            'pages:about',
            'services:list',
            'programs:list',
            'projects:list',
            'press:press_room',
            'press:events',
            'press:publications',
            'press:annual_reports',
            'engagement:need_help',
            'engagement:jump_in',
            'donations:donate',
            'engagement:contact',
            'pages:privacy',
            'pages:terms',
        ]

    def location(self, item):
        return reverse(item)


class ServiceSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.7

    def items(self):
        return Service.objects.filter(is_published=True)


class ProgramSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.7

    def items(self):
        return Program.objects.filter(is_published=True)


class ProjectSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.7

    def items(self):
        return Project.objects.filter(is_published=True)


class EventSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.6

    def items(self):
        return Event.objects.filter(is_published=True)


class PublicationSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.6

    def items(self):
        return Publication.objects.filter(is_published=True)


sitemaps = {
    'static': StaticViewSitemap,
    'services': ServiceSitemap,
    'programs': ProgramSitemap,
    'projects': ProjectSitemap,
    'events': EventSitemap,
    'publications': PublicationSitemap,
}
