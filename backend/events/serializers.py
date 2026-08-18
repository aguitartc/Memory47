from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.ModelSerializer):
    responsible_username = serializers.ReadOnlyField(source='responsible.username')
    created_by_username = serializers.ReadOnlyField(source='created_by.username')
    item_name = serializers.ReadOnlyField(source='item.name')
    location_name = serializers.ReadOnlyField(source='location.name')

    class Meta:
        model = Event
        fields = [
            'id', 'workspace', 'timestamp', 'event_type', 'item', 'item_name',
            'location', 'location_name', 'responsible', 'responsible_username',
            'description', 'created_by', 'created_by_username', 'created_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at']

    def create(self, validated_data):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            validated_data['created_by'] = request.user
        return super().create(validated_data)
