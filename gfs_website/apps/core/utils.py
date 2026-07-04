from django.conf import settings
from django.core.mail import send_mail


def notify_admin(subject, message):
    """Send optional email notification to admin."""
    admin_email = getattr(settings, 'ADMIN_EMAIL', None)
    if not admin_email:
        return
    try:
        send_mail(
            subject=f'[GFS] {subject}',
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[admin_email],
            fail_silently=True,
        )
    except Exception:
        pass
