from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
import uuid


class Location(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(
        'workspaces.Workspace',
        on_delete=models.CASCADE,
        related_name='locations'
    )
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=100, unique=True, blank=True, null=True)
    qr_code = models.CharField(max_length=255, unique=True, blank=True, null=True)
    location_type = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='locations/', blank=True, null=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children'
    )
    is_active = models.BooleanField(default=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_locations'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def clean(self):
        super().clean()
        if self.parent:
            # Prevent self-parenting
            if self.pk and self.parent_id == self.pk:
                raise ValidationError("Una ubicación no puede ser hija de sí misma.")
            
            # Prevent cycles
            ancestor = self.parent
            while ancestor is not None:
                if ancestor.pk == self.pk:
                    raise ValidationError("Se ha detectado un ciclo en la jerarquía de ubicaciones.")
                ancestor = ancestor.parent

    def save(self, *args, **kwargs):
        self.full_clean()
        if not self.code:
            self.code = f"LOC-{uuid.uuid4().hex[:8].upper()}"
        if not self.qr_code:
            self.qr_code = f"QR-LOC-{uuid.uuid4().hex[:12].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
