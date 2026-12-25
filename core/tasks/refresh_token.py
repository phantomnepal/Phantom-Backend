from celery import shared_task
from django.utils import timezone

from core.models.auth_refresh_token import AuthRefreshToken


@shared_task
def cleanup_expired_refresh_tokens():

    deleted_count, _ = AuthRefreshToken.objects.filter(
        expires_at__lte=timezone.now()
    ).delete()

    return deleted_count