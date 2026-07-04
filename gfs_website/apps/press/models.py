from django.core.validators import FileExtensionValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field

from apps.core.models import BaseModel, PublishableModel, SEOModel


class Event(BaseModel, PublishableModel, SEOModel):
    class EventType(models.TextChoices):
        UPCOMING = 'upcoming', 'Upcoming'
        RECENT = 'recent', 'Recent'

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    event_type = models.CharField(max_length=20, choices=EventType.choices, default=EventType.UPCOMING)
    short_description = models.TextField(blank=True)
    description = CKEditor5Field('Description', config_name='extends', blank=True)
    event_date = models.DateField()
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    location = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    registration_link = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        ordering = ['-event_date']
        indexes = [
            models.Index(fields=['event_type', 'is_published']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('press:event_detail', kwargs={'slug': self.slug})


class Publication(BaseModel, PublishableModel, SEOModel):
    class PublicationType(models.TextChoices):
        RESEARCH = 'research', 'Research'
        PUBLICATION = 'publication', 'Publication'
        ANNUAL_REPORT = 'annual_report', 'Annual Report'

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    publication_type = models.CharField(
        max_length=20,
        choices=PublicationType.choices,
        default=PublicationType.PUBLICATION,
    )
    year = models.PositiveIntegerField(null=True, blank=True)
    author = models.CharField(max_length=200, blank=True)
    short_description = models.TextField(blank=True)
    description = CKEditor5Field('Description', config_name='extends', blank=True)
    cover_image = models.ImageField(upload_to='publications/', blank=True, null=True)
    file = models.FileField(
        upload_to='publications/files/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])],
    )

    class Meta:
        verbose_name = 'Publication'
        verbose_name_plural = 'Publications'
        ordering = ['-year', '-created_at']
        indexes = [
            models.Index(fields=['publication_type', 'is_published']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        if self.publication_type == self.PublicationType.ANNUAL_REPORT:
            return reverse('press:report_detail', kwargs={'slug': self.slug})
        return reverse('press:publication_detail', kwargs={'slug': self.slug})
