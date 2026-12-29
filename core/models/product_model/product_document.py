
from django.db import models


class ProductDocument(models.Model):

    class Visibility(models.TextChoices):
        PUBLIC = "public", "Public"
        PRIVATE = "private", "Private"

    product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="documents"
    )

    document_name = models.CharField(
        max_length=255
    )

    document_type = models.CharField(
        max_length=100
    )

    file_url = models.URLField(max_length=1000)

    cloudinary_public_id = models.CharField(
        max_length=255,
        blank=True
    )

    visibility = models.CharField(
        max_length=20,
        choices=Visibility.choices,
        default=Visibility.PUBLIC
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "product_documents"

    def __str__(self):
        return self.document_name
