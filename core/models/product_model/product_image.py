from django.db import models
from django.db.models import Q


class ProductImage(models.Model):

    class ImageType(models.TextChoices):
        FRONT = "front", "Front View"
        BACK = "back", "Back View"
        SIDE = "side", "Side View"
        TOP = "top", "Top View"
        DETAIL = "detail", "Detail View"
        GALLERY = "gallery", "Gallery"

    product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="images"
    )

    image_url = models.URLField(max_length=500)

    cloudinary_public_id = models.CharField(
        max_length=255
    )

    image_type = models.CharField(
        max_length=20,
        choices=ImageType.choices,
        default=ImageType.GALLERY
    )

    alt_text = models.CharField(
        max_length=255,
        blank=True
    )

    caption = models.CharField(
        max_length=500,
        blank=True
    )

    is_primary = models.BooleanField(default=False)

    sort_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "product_images"
        ordering = ["sort_order"]

        constraints = [
            models.UniqueConstraint(
                fields=["product"],
                condition=Q(is_primary=True),
                name="one_primary_image_per_product"
            )
        ]

    def __str__(self):
        return f"{self.product.name} - {self.image_type}"