
from django.db import models


class ProductSpecification(models.Model):

    product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="specifications"
    )

    specification = models.CharField(
        max_length=255
    )

    value = models.CharField(
        max_length=500
    )

    unit = models.CharField(
        max_length=50,
        blank=True
    )

    group = models.CharField(
        max_length=100,
        blank=True
    )

    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "product_specifications"
        ordering = ["display_order"]

    def __str__(self):
        return f"{self.specification}: {self.value}"
