from django.conf import settings
from django.db import models
import uuid


class Event(models.Model):
    EVENT_TYPES = [
        ('purchase', 'Compra'),
        ('relocation', 'Cambio de ubicación'),
        ('sale', 'Venta'),
        ('donation', 'Donación'),
        ('trash', 'Tirado a la basura'),
        ('loss', 'Pérdida'),
        ('loan', 'Préstamo'),
        ('return', 'Devolución'),
        ('revision', 'Revisión'),
        ('maintenance', 'Mantenimiento'),
        ('other', 'Otro'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(
        'workspaces.Workspace',
        on_delete=models.CASCADE,
        related_name='events'
    )
    timestamp = models.DateTimeField()
    event_type = models.CharField(max_length=50, choices=EVENT_TYPES, default='other')
    item = models.ForeignKey(
        'inventory.Item',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='events'
    )
    location = models.ForeignKey(
        'locations.Location',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='events'
    )
    responsible = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='responsible_events'
    )
    description = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='created_events'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.get_event_type_display()} at {self.timestamp}"
