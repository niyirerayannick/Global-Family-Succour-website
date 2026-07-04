from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

from apps.core.models import BaseModel, OrderableModel, PublishableModel


class DonationPageContent(BaseModel):
    title = models.CharField(max_length=200, default='Donate')
    description = CKEditor5Field('Description', config_name='extends', blank=True)
    bank_account_info = models.TextField(blank=True)
    mobile_money_info = models.TextField(blank=True)
    payment_link = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Donation Page Content'
        verbose_name_plural = 'Donation Page Content'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class DonationMethod(BaseModel, PublishableModel, OrderableModel):
    class MethodType(models.TextChoices):
        BANK = 'bank', 'Bank Transfer'
        MOBILE_MONEY = 'mobile_money', 'Mobile Money'
        ONLINE = 'online', 'Online Payment'
        OTHER = 'other', 'Other'

    title = models.CharField(max_length=150)
    method_type = models.CharField(max_length=20, choices=MethodType.choices, default=MethodType.BANK)
    details = models.TextField(blank=True)
    instructions = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Donation Method'
        verbose_name_plural = 'Donation Methods'
        ordering = ['order']

    def __str__(self):
        return self.title


class DonationCategory(BaseModel, PublishableModel, OrderableModel):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Donation Category'
        verbose_name_plural = 'Donation Categories'
        ordering = ['order']

    def __str__(self):
        return self.name


class DonationRecord(BaseModel):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        RECEIVED = 'received', 'Received'
        CONFIRMED = 'confirmed', 'Confirmed'
        FAILED = 'failed', 'Failed'

    donor_name = models.CharField(max_length=150)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10, default='RWF')
    donation_purpose = models.CharField(max_length=200, blank=True)
    payment_method = models.CharField(max_length=100, blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Donation Record'
        verbose_name_plural = 'Donation Records'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.donor_name} – {self.amount} {self.currency}'
