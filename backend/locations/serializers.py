from rest_framework import serializers
from .models import Location


class LocationSerializer(serializers.ModelSerializer):
    children_count = serializers.IntegerField(source='children.count', read_only=True)
    parent_name = serializers.ReadOnlyField(source='parent.name')

    class Meta:
        model = Location
        fields = [
            'id', 'workspace', 'name', 'code', 'qr_code', 'location_type',
            'description', 'image', 'parent', 'parent_name', 'children_count',
            'is_active', 'owner', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'code', 'qr_code', 'created_at', 'updated_at']

    def validate(self, attrs):
        instance = Location(**attrs)
        if self.instance:
            instance.pk = self.instance.pk
        try:
            instance.clean()
        except Exception as e:
            raise serializers.ValidationError(str(e))
        return attrs
