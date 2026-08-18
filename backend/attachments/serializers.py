from rest_framework import serializers
from .models import Attachment


class AttachmentSerializer(serializers.ModelSerializer):
    uploaded_by_username = serializers.ReadOnlyField(source='uploaded_by.username')

    class Meta:
        model = Attachment
        fields = [
            'id', 'workspace', 'name', 'file', 'mime_type', 'size',
            'uploaded_by', 'uploaded_by_username', 'item', 'location',
            'event', 'created_at'
        ]
        read_only_fields = ['id', 'size', 'mime_type', 'uploaded_by', 'created_at']

    def create(self, validated_data):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            validated_data['uploaded_by'] = request.user
        return super().create(validated_data)
