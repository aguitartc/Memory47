from rest_framework import views, permissions, status
from rest_framework.response import Response
from backend.inventory.models import Item
from backend.inventory.serializers import ItemSerializer
from backend.locations.models import Location
from backend.locations.serializers import LocationSerializer


class QRResolveView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, qr_code):
        # Check Item
        try:
            item = Item.objects.get(qr_code=qr_code)
            serializer = ItemSerializer(item, context={'request': request})
            return Response({
                "type": "item",
                "data": serializer.data
            })
        except Item.DoesNotExist:
            pass

        # Check Location
        try:
            location = Location.objects.get(qr_code=qr_code)
            serializer = LocationSerializer(location, context={'request': request})
            return Response({
                "type": "location",
                "data": serializer.data
            })
        except Location.DoesNotExist:
            pass

        return Response(
            {"error": "Código QR no encontrado o inválido."},
            status=status.HTTP_404_NOT_FOUND
        )
