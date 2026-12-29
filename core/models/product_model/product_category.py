from django.db import models
from django.db.models import Q


class ProductCategory(models.Model):

    product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="product_categories"
    )

    category = models.ForeignKey(
        "core.Category",
        on_delete=models.PROTECT,
        related_name="category_products"
    )

    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "product_categories"

        constraints = [
            models.UniqueConstraint(
                fields=["product", "category"],
                name="unique_product_category"
            ),

            models.UniqueConstraint(
                fields=["product"],
                condition=Q(is_primary=True),
                name="one_primary_category_per_product"
            )
        ]

    def __str__(self):
        return f"{self.product.name} - {self.category.name}"