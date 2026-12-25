
from django.db import models


class ProductAvailability(models.Model):

    class AvailabilityStatus(models.TextChoices):
        IN_STOCK = "in_stock", "In Stock"
        MADE_TO_ORDER = "made_to_order", "Made to Order"
        PRE_ORDER = "pre_order", "Pre-order"
        OUT_OF_STOCK = "out_of_stock", "Out of Stock"

    product = models.OneToOneField(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="availability"
    )

    availability = models.CharField(
        max_length=30,
        choices=AvailabilityStatus.choices,
        default=AvailabilityStatus.OUT_OF_STOCK
    )

    quantity = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    lead_time = models.CharField(
        max_length=100,
        blank=True
    )

    notes = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "product_availability"

    def __str__(self):
        return f"{self.product.name} Availability"
