from django.db import models
from backend.inventory.models import Item
import uuid


class DepreciationRule(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(
        'workspaces.Workspace',
        on_delete=models.CASCADE,
        related_name='depreciation_rules'
    )
    category = models.CharField(max_length=100, blank=True, null=True, unique=True)
    useful_life_years = models.PositiveIntegerField(default=5)
    residual_value_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00) # percentage of purchase price

    def __str__(self):
        return f"Rule for {self.category or 'General'} ({self.useful_life_years} years)"
