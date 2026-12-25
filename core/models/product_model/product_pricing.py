
from django.db import models


class ProductPricing(models.Model):

    class PricingType(models.TextChoices):
        FIXED = "fixed", "Fixed Price"
        INQUIRY = "inquiry", "Inquiry Based"

    product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="prices"
    )

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    currency = models.CharField(
        max_length=3
    )

    pricing_type = models.CharField(
        max_length=20,
        choices=PricingType.choices,
        default=PricingType.FIXED
    )

    moq = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "product_pricing"

    def __str__(self):
        return f"{self.product.name} - {self.currency}"
