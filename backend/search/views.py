from rest_framework import views, permissions
from rest_framework.response import Response
from django.db.models import Q
from backend.inventory.models import Item
from backend.inventory.serializers import ItemSerializer
from backend.locations.models import Location
from backend.locations.serializers import LocationSerializer


class GlobalSearchView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        query = request.query_params.get('q', '')
        workspace_id = request.query_params.get('workspace')

        if not query:
            return Response({"items": [], "locations": []})

        item_qs = Item.objects.all()
        location_qs = Location.objects.all()

        if workspace_id:
            item_qs = item_qs.filter(workspace_id=workspace_id)
            location_qs = location_qs.filter(workspace_id=workspace_id)

        item_qs = item_qs.filter(
            Q(name__icontains=query) |
            Q(code__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query) |
            Q(supplier__icontains=query)
        )

        location_qs = location_qs.filter(
            Q(name__icontains=query) |
            Q(code__icontains=query) |
            Q(description__icontains=query) |
            Q(location_type__icontains=query)
        )

        item_serializer = ItemSerializer(item_qs[:20], many=True, context={'request': request})
        location_serializer = LocationSerializer(location_qs[:20], many=True, context={'request': request})

        return Response({
            "items": item_serializer.data,
            "locations": location_serializer.data
        })
