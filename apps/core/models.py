from django.db import models
from django.utils import timezone
from django_ckeditor_5.fields import CKEditor5Field


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class PublishableModel(models.Model):
    is_published = models.BooleanField(default=True, db_index=True)
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True

    def publish(self):
        self.is_published = True
        self.published_at = timezone.now()
        self.save(update_fields=['is_published', 'published_at', 'updated_at'])

    def unpublish(self):
        self.is_published = False
        self.save(update_fields=['is_published', 'updated_at'])


class SEOModel(models.Model):
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    meta_image = models.ImageField(upload_to='seo/', blank=True, null=True)

    class Meta:
        abstract = True

    def get_meta_title(self):
        return self.meta_title or getattr(self, 'title', '')

    def get_meta_description(self):
        if self.meta_description:
            return self.meta_description
        for field in ('short_description', 'intro', 'subtitle'):
            value = getattr(self, field, None)
            if value:
                return str(value)[:160]
        return ''


class OrderableModel(models.Model):
    order = models.PositiveIntegerField(default=0, db_index=True)

    class Meta:
        abstract = True
        ordering = ['order']


class SiteSetting(BaseModel):
    organization_name = models.CharField(max_length=255, default='Global Family Succour Organization')
    short_name = models.CharField(max_length=50, default='GFS')
    organization_type = models.CharField(max_length=100, default='Christian Non-Profit Organization')
    tagline = models.CharField(
        max_length=500,
        default='Restoring Families. Empowering Youth. Building Strong Communities.',
    )
    logo = models.ImageField(upload_to='branding/', blank=True, null=True)
    favicon = models.ImageField(upload_to='branding/', blank=True, null=True)
    email = models.EmailField(default='info@globalfamilysuccour.org')
    phone = models.CharField(max_length=30, default='+250784816879')
    alternative_phone = models.CharField(max_length=30, blank=True, default='+250795465661')
    address = models.CharField(max_length=255, default='Rwanda')
    map_embed_url = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    x_twitter = models.URLField(blank=True)
    whatsapp = models.CharField(max_length=50, blank=True)
    footer_description = models.TextField(
        blank=True,
        default=(
            'Global Family Succour Organization (GFS) is a Christian, non-profit organization '
            'dedicated to supporting and empowering families in need.'
        ),
    )
    who_we_are = CKEditor5Field('Who We Are', config_name='extends', blank=True)
    vision = models.TextField(
        blank=True,
        default='Leading global transformation by empowering families to overcome challenges and unlock their potential.',
    )
    mission = models.TextField(
        blank=True,
        default='Uplifting families through holistic care, empowering them to overcome challenges and thrive.',
    )
    default_meta_title = models.CharField(max_length=200, blank=True)
    default_meta_description = models.TextField(blank=True)
    default_meta_image = models.ImageField(upload_to='seo/', blank=True, null=True)
    maintenance_mode = models.BooleanField(
        default=False,
        help_text='When enabled, public visitors see a maintenance page. Staff and dashboard users can still access the site.',
    )
    maintenance_message = models.TextField(
        blank=True,
        default=(
            'We are currently performing scheduled maintenance to improve your experience. '
            'Please check back shortly. Thank you for your patience.'
        ),
        help_text='Message shown on the public maintenance page.',
    )


    class Meta:
        verbose_name = 'Site Setting'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.organization_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class LegalPage(BaseModel, PublishableModel, SEOModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = CKEditor5Field('Content', config_name='extends')
    bible_verse = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Legal Page'
        verbose_name_plural = 'Legal Pages'
        ordering = ['title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('pages:legal', kwargs={'slug': self.slug})
