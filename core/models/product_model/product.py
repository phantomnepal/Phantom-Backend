from django.db import models


class Product(models.Model):

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"
        ARCHIVED = "archived", "Archived"

    # Basic product information
    name = models.CharField(max_length=255)

    slug = models.SlugField(
        max_length=255,
        unique=True
    )

    sku = models.CharField(
        max_length=100,
        unique=True
    )

    model_number = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    # Product descriptions
    short_description = models.CharField(
        max_length=500,
        blank=True
    )

    long_description = models.TextField(
        blank=True
    )

    # Product category relationship
    categories = models.ManyToManyField(
    "core.Category",
    through="core.ProductCategory",
    through_fields=("product", "category"),
    related_name="products",
    blank=True
)
    # Product status
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT
    )

    is_featured = models.BooleanField(
        default=False
    )

    # Internal information (not exposed in public API)
    internal_notes = models.TextField(
        blank=True,
        null=True
    )

    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "products"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name