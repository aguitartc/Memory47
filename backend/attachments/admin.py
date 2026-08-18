from django.contrib import admin
from .models import Attachment


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'workspace', 'mime_type', 'size', 'uploaded_by', 'created_at')
    search_fields = ('name', 'mime_type')
    list_filter = ('workspace', 'created_at')
