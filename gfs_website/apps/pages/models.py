from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field

from apps.core.models import BaseModel, OrderableModel, PublishableModel, SEOModel


class HeroSlide(BaseModel, PublishableModel, OrderableModel):
    title = models.CharField(max_length=300)
    subtitle = models.TextField(blank=True)
    image = models.ImageField(upload_to='hero/', blank=True, null=True)
    button_text = models.CharField(max_length=100, blank=True, default='Need Help')
    button_url = models.CharField(max_length=200, blank=True, default='/need-help/')
    secondary_button_text = models.CharField(max_length=100, blank=True, default='Donate')
    secondary_button_url = models.CharField(max_length=200, blank=True, default='/donate/')
    tertiary_button_text = models.CharField(max_length=100, blank=True, default='Join Us')
    tertiary_button_url = models.CharField(max_length=200, blank=True, default='/jump-in/')

    class Meta:
        verbose_name = 'Hero Slide'
        verbose_name_plural = 'Hero slides'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class Page(BaseModel, PublishableModel, SEOModel):
    class TemplateType(models.TextChoices):
        DEFAULT = 'default', 'Default'
        ABOUT = 'about', 'About'
        HOME = 'home', 'Home'
        CUSTOM = 'custom', 'Custom'

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    intro = models.TextField(blank=True)
    content = CKEditor5Field('Content', config_name='extends', blank=True)
    featured_image = models.ImageField(upload_to='pages/', blank=True, null=True)
    template_type = models.CharField(
        max_length=20,
        choices=TemplateType.choices,
        default=TemplateType.DEFAULT,
    )

    class Meta:
        verbose_name = 'Page'
        verbose_name_plural = 'Pages'
        ordering = ['title']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        if self.slug == 'about':
            return reverse('pages:about')
        return reverse('pages:page_detail', kwargs={'slug': self.slug})


class PageSection(BaseModel, PublishableModel, OrderableModel):
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='sections')
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    content = CKEditor5Field('Content', config_name='extends', blank=True)
    image = models.ImageField(upload_to='page_sections/', blank=True, null=True)
    button_text = models.CharField(max_length=100, blank=True)
    button_url = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name = 'Page Section'
        verbose_name_plural = 'Page Sections'
        ordering = ['order']

    def __str__(self):
        return f'{self.page.title} – {self.title}'


class ImpactStat(BaseModel, PublishableModel, OrderableModel):
    label = models.CharField(max_length=100)
    number = models.PositiveIntegerField(default=0)
    suffix = models.CharField(max_length=10, blank=True, default='+')
    icon = models.CharField(max_length=50, blank=True, default='heart')

    class Meta:
        verbose_name = 'Impact Stat'
        verbose_name_plural = 'Impact Stats'
        ordering = ['order']

    def __str__(self):
        return f'{self.label}: {self.number}{self.suffix}'


class Value(BaseModel, PublishableModel, OrderableModel):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, default='star')

    class Meta:
        verbose_name = 'Value'
        verbose_name_plural = 'Values'
        ordering = ['order']

    def __str__(self):
        return self.title


class TeamMember(BaseModel, PublishableModel, OrderableModel):
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=150)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)

    class Meta:
        verbose_name = 'Team Member'
        verbose_name_plural = 'Team Members'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Partner(BaseModel, PublishableModel, OrderableModel):
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='partners/', blank=True, null=True)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Partner'
        verbose_name_plural = 'Partners'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Testimonial(BaseModel, PublishableModel, OrderableModel):
    full_name = models.CharField(max_length=150)
    role = models.CharField(max_length=150, blank=True)
    testimony = models.TextField()
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    consent_given = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.full_name


class GalleryItem(BaseModel, PublishableModel, OrderableModel):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    video_url = models.URLField(blank=True)
    caption = models.TextField(blank=True)
    category = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name = 'Gallery Item'
        verbose_name_plural = 'Gallery Items'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title
