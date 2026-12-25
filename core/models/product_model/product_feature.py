
from django.db import models


class ProductFeature(models.Model):

    product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="features"
    )

    title = models.CharField(
        max_length=255
    )

    description = models.TextField(
        blank=True
    )

    sort_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "product_features"
        ordering = ["sort_order"]

    def __str__(self):
        return self.title
