from django.db import models

from apps.core.models import BaseModel


class StatusChoices(models.TextChoices):
    NEW = 'new', 'New'
    REVIEWED = 'reviewed', 'Reviewed'
    IN_PROGRESS = 'in_progress', 'In Progress'
    CLOSED = 'closed', 'Closed'


class ContactStatus(models.TextChoices):
    NEW = 'new', 'New'
    READ = 'read', 'Read'
    REPLIED = 'replied', 'Replied'
    ARCHIVED = 'archived', 'Archived'


class ContactMessage(BaseModel):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=ContactStatus.choices,
        default=ContactStatus.NEW,
        db_index=True,
    )

    class Meta:
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} – {self.subject}'


class HelpRequest(BaseModel):
    class Sex(models.TextChoices):
        MALE = 'male', 'Male'
        FEMALE = 'female', 'Female'
        OTHER = 'other', 'Other'
        PREFER_NOT = 'prefer_not', 'Prefer not to say'

    class HelpType(models.TextChoices):
        COUNSELING = 'counseling', 'Counseling'
        FAMILY_MEDIATION = 'family_mediation', 'Family Mediation'
        YOUTH_SUPPORT = 'youth_support', 'Youth Support'
        PARENTING_GUIDANCE = 'parenting_guidance', 'Parenting Guidance'
        EMERGENCY = 'emergency', 'Emergency Social Assistance'
        OTHER = 'other', 'Other'

    full_name = models.CharField(max_length=150)
    age = models.PositiveIntegerField(null=True, blank=True)
    sex = models.CharField(max_length=20, choices=Sex.choices, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30)
    district = models.CharField(max_length=150, blank=True, verbose_name='District / Location')
    help_type = models.CharField(max_length=30, choices=HelpType.choices)
    message = models.TextField(verbose_name='Message / Brief Summary')
    consent = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.NEW,
        db_index=True,
    )
    internal_notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Help Request'
        verbose_name_plural = 'Help Requests'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} – {self.get_help_type_display()}'


class VolunteerApplication(BaseModel):
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    location = models.CharField(max_length=150, blank=True)
    skills = models.TextField(blank=True)
    availability = models.CharField(max_length=200, blank=True)
    area_of_interest = models.CharField(max_length=200, blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.NEW,
        db_index=True,
    )

    class Meta:
        verbose_name = 'Volunteer Application'
        verbose_name_plural = 'Volunteer Applications'
        ordering = ['-created_at']

    def __str__(self):
        return self.full_name


class PartnerApplication(BaseModel):
    organization_name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    partnership_type = models.CharField(max_length=150, blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.NEW,
        db_index=True,
    )

    class Meta:
        verbose_name = 'Partner Application'
        verbose_name_plural = 'Partner Applications'
        ordering = ['-created_at']

    def __str__(self):
        return self.organization_name


class MemberApplication(BaseModel):
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    location = models.CharField(max_length=150, blank=True)
    reason_for_joining = models.TextField(blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.NEW,
        db_index=True,
    )

    class Meta:
        verbose_name = 'Member Application'
        verbose_name_plural = 'Member Applications'
        ordering = ['-created_at']

    def __str__(self):
        return self.full_name


class JumpInOption(BaseModel):
    """Editable Jump In participation cards."""
    title = models.CharField(max_length=150)
    description = models.TextField()
    button_text = models.CharField(max_length=100, default='Get Started')
    button_url = models.CharField(max_length=200)
    icon = models.CharField(max_length=50, blank=True, default='users')
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Jump In Option'
        verbose_name_plural = 'Jump In Options'
        ordering = ['order']

    def __str__(self):
        return self.title
