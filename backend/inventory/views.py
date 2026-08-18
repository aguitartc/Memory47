from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Item, MovementHistory
from .serializers import ItemSerializer, MovementHistorySerializer


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['workspace', 'current_location', 'status', 'category', 'is_container']

    def get_queryset(self):
        queryset = Item.objects.all()
        workspace_id = self.request.query_params.get('workspace')
        if workspace_id:
            queryset = queryset.filter(workspace_id=workspace_id)
        return queryset

    @action(detail=False, methods=['post'])
    def bulk_move(self, request):
        item_ids = request.data.get('item_ids', [])
        new_location_id = request.data.get('location_id')
        comment = request.data.get('comment', 'Movimiento masivo')

        if not item_ids or not new_location_id:
            return Response(
                {"error": "Se requieren 'item_ids' y 'location_id'."},
                status=status.HTTP_400_BAD_REQUEST
            )

        items = Item.objects.filter(id__in=item_ids)
        updated_count = 0
        for item in items:
            old_loc = item.current_location
            item.current_location_id = new_location_id
            if request.user.is_authenticated:
                item.modified_by = request.user
            item.save()

            MovementHistory.objects.create(
                item=item,
                previous_location=old_loc,
                new_location_id=new_location_id,
                responsible=request.user if request.user.is_authenticated else None,
                comment=comment,
                reason="Bulk move"
            )
            updated_count += 1

        return Response({"status": f"Movidos {updated_count} objetos exitosamente."})


class MovementHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MovementHistory.objects.all()
    serializer_class = MovementHistorySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['item', 'previous_location', 'new_location', 'responsible']
