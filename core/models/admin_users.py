from django.db import models
from django.db.models import Q
class AdminUser(models.Model):
    admin_user_id = models.BigAutoField(primary_key=True)

    email = models.EmailField(
        max_length=255,
    )

    password_hash = models.CharField(
        max_length=255
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        null=True,
        blank=True
    )
    deleted_at=models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        db_table = "admin_users"
        constraints = [
            models.UniqueConstraint(
                fields=["email"],
                condition=Q(deleted_at__isnull=True),
                name="unique_active_admin_email"
            )
        ]

    def __str__(self):
        return self.email