from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field

from apps.core.models import BaseModel, OrderableModel, PublishableModel, SEOModel


class Service(BaseModel, PublishableModel, SEOModel, OrderableModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    subtitle = models.CharField(max_length=300, blank=True)
    short_description = models.TextField(blank=True)
    description = CKEditor5Field('Description', config_name='extends', blank=True)
    icon = models.CharField(max_length=50, blank=True, default='heart')
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    call_to_action = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name = 'Service'
        verbose_name_plural = 'Services'
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('services:detail', kwargs={'slug': self.slug})
