from django.conf import settings
from django.db import models
import uuid


class Item(models.Model):
    STATUS_CHOICES = [
        ('in_possession', 'En posesión'),
        ('sold', 'Vendido'),
        ('donated', 'Donado'),
        ('trashed', 'Tirado a la basura'),
        ('lost', 'Perdido'),
        ('lent', 'Prestado'),
        ('other', 'Otro'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(
        'workspaces.Workspace',
        on_delete=models.CASCADE,
        related_name='items'
    )
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=100, unique=True, blank=True, null=True)
    qr_code = models.CharField(max_length=255, unique=True, blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='inventory/items/', blank=True, null=True)
    tags = models.JSONField(default=list, blank=True)
    description = models.TextField(blank=True, null=True)
    
    purchase_date = models.DateField(blank=True, null=True)
    purchase_price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    currency = models.CharField(max_length=3, default='EUR')
    supplier = models.CharField(max_length=255, blank=True, null=True)
    invoice_ref = models.CharField(max_length=100, blank=True, null=True)

    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='in_possession')
    status_changed_date = models.DateTimeField(blank=True, null=True)
    destination_description = models.TextField(blank=True, null=True)

    current_location = models.ForeignKey(
        'locations.Location',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='items'
    )
    is_container = models.BooleanField(default=False)
    parent_item = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='contained_items'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    modified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='modified_items'
    )

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = f"ITM-{uuid.uuid4().hex[:8].upper()}"
        if not self.qr_code:
            self.qr_code = f"QR-ITM-{uuid.uuid4().hex[:12].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.code})"


class MovementHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='movements'
    )
    previous_location = models.ForeignKey(
        'locations.Location',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='previous_movements'
    )
    new_location = models.ForeignKey(
        'locations.Location',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='new_movements'
    )
    timestamp = models.DateTimeField(auto_now_add=True)
    responsible = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='item_movements'
    )
    comment = models.TextField(blank=True, null=True)
    reason = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"Move {self.item.name} to {self.new_location} at {self.timestamp}"
