from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field

from apps.core.models import BaseModel, OrderableModel, PublishableModel, SEOModel


class Project(BaseModel, PublishableModel, SEOModel, OrderableModel):
    class Status(models.TextChoices):
        UPCOMING = 'upcoming', 'Upcoming'
        ACTIVE = 'active', 'Active'
        COMPLETED = 'completed', 'Completed'

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=100, blank=True)
    short_description = models.TextField(blank=True)
    description = CKEditor5Field('Description', config_name='extends', blank=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    impact_summary = models.TextField(blank=True)
    is_featured = models.BooleanField(default=False, db_index=True)

    class Meta:
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('projects:detail', kwargs={'slug': self.slug})


class ProjectGallery(BaseModel, OrderableModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name = 'Project Gallery Image'
        verbose_name_plural = 'Project Gallery Images'
        ordering = ['order']

    def __str__(self):
        return f'{self.project.title} – {self.caption or self.pk}'
