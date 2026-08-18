from django.conf import settings
from django.db import models
import uuid


class Attachment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(
        'workspaces.Workspace',
        on_delete=models.CASCADE,
        related_name='attachments'
    )
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to='attachments/')
    mime_type = models.CharField(max_length=100, blank=True, null=True)
    size = models.BigIntegerField(default=0)
    
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='attachments'
    )
    item = models.ForeignKey(
        'inventory.Item',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='attachments'
    )
    location = models.ForeignKey(
        'locations.Location',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='attachments'
    )
    event = models.ForeignKey(
        'events.Event',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='attachments'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if self.file:
            self.size = self.file.size
            if not self.mime_type:
                import mimetypes
                mime_type, _ = mimetypes.guess_type(self.file.name)
                self.mime_type = mime_type or 'application/octet-stream'
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
