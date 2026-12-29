
from django.db import models
from django.db.models import F, Q


class ProductRelationship(models.Model):

    class RelationshipType(models.TextChoices):
        RELATED = "related", "Related"
        COMPATIBLE = "compatible", "Compatible"
        ACCESSORY = "accessory", "Accessory"

    product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="product_relationships"
    )

    related_product = models.ForeignKey(
        "core.Product",
        on_delete=models.CASCADE,
        related_name="related_to"
    )

    relationship_type = models.CharField(
        max_length=20,
        choices=RelationshipType.choices
    )

    class Meta:
        db_table = "product_relationships"

        constraints = [
            models.CheckConstraint(
                condition=~Q(product=F("related_product")),
                name="prevent_product_self_relationship"
            ),

            models.UniqueConstraint(
                fields=[
                    "product",
                    "related_product",
                    "relationship_type"
                ],
                name="unique_product_relationship"
            )
        ]

    def __str__(self):
        return (
            f"{self.product.name} - "
            f"{self.related_product.name}"
        )
