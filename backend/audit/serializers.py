from rest_framework import serializers
from .models import AuditLog


class AuditLogSerializer(serializers.ModelSerializer):
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = AuditLog
        fields = ['id', 'workspace', 'user', 'username', 'action', 'model_name', 'object_id', 'timestamp', 'ip_address', 'details']
        read_only_fields = fields
