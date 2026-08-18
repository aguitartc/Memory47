from rest_framework import serializers
from .models import Item, MovementHistory


class MovementHistorySerializer(serializers.ModelSerializer):
    responsible_username = serializers.ReadOnlyField(source='responsible.username')
    previous_location_name = serializers.ReadOnlyField(source='previous_location.name')
    new_location_name = serializers.ReadOnlyField(source='new_location.name')

    class Meta:
        model = MovementHistory
        fields = [
            'id', 'item', 'previous_location', 'previous_location_name',
            'new_location', 'new_location_name', 'timestamp', 'responsible',
            'responsible_username', 'comment', 'reason'
        ]
        read_only_fields = ['id', 'timestamp', 'responsible']


class ItemSerializer(serializers.ModelSerializer):
    current_location_name = serializers.ReadOnlyField(source='current_location.name')
    modified_by_username = serializers.ReadOnlyField(source='modified_by.username')
    movements = MovementHistorySerializer(many=True, read_only=True)

    class Meta:
        model = Item
        fields = [
            'id', 'workspace', 'name', 'code', 'qr_code', 'category', 'image',
            'tags', 'description', 'purchase_date', 'purchase_price', 'currency',
            'supplier', 'invoice_ref', 'status', 'status_changed_date',
            'destination_description', 'current_location', 'current_location_name',
            'is_container', 'parent_item', 'created_at', 'updated_at',
            'modified_by', 'modified_by_username', 'movements'
        ]
        read_only_fields = ['id', 'code', 'qr_code', 'created_at', 'updated_at', 'modified_by']

    def create(self, validated_data):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            validated_data['modified_by'] = request.user
        return super().create(validated_data)

    def update(self, instance, validated_data):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            validated_data['modified_by'] = request.user
        
        old_location = instance.current_location
        new_location = validated_data.get('current_location', old_location)

        instance = super().update(instance, validated_data)

        if old_location != new_location:
            MovementHistory.objects.create(
                item=instance,
                previous_location=old_location,
                new_location=new_location,
                responsible=request.user if request and request.user.is_authenticated else None,
                comment="Actualización de ubicación automática"
            )

        return instance
