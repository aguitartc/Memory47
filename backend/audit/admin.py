from django.contrib import admin
from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'workspace', 'user', 'action', 'model_name', 'object_id', 'ip_address')
    list_filter = ('workspace', 'action', 'model_name', 'timestamp')
    search_fields = ('object_id', 'user__username', 'ip_address')
