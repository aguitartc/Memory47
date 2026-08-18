from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import DepreciationRule
from .serializers import DepreciationRuleSerializer
from backend.inventory.models import Item


class DepreciationRuleViewSet(viewsets.ModelViewSet):
    queryset = DepreciationRule.objects.all()
    serializer_class = DepreciationRuleSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['workspace', 'category']

    def get_queryset(self):
        queryset = DepreciationRule.objects.all()
        workspace_id = self.request.query_params.get('workspace')
        if workspace_id:
            queryset = queryset.filter(workspace_id=workspace_id)
        return queryset

    @action(detail=False, methods=['get'], url_path='calculate/(?P<item_id>[^/.]+)')
    def calculate_item_depreciation(self, request, item_id=None):
        try:
            item = Item.objects.get(id=item_id)
        except Item.DoesNotExist:
            return Response({"error": "Objeto no encontrado."}, status=status.HTTP_404_NOT_FOUND)

        if not item.purchase_price or not item.purchase_date:
            return Response({"error": "El objeto no tiene precio o fecha de compra."}, status=status.HTTP_400_BAD_REQUEST)

        rule = DepreciationRule.objects.filter(workspace=item.workspace, category=item.category).first()
        if not rule:
            rule = DepreciationRule.objects.filter(workspace=item.workspace, category__isnull=True).first()

        useful_life = rule.useful_life_years if rule else 5
        residual_pct = rule.residual_value_percentage if rule else 0.00

        purchase_price = float(item.purchase_price)
        residual_value = purchase_price * float(residual_pct) / 100.0

        today = timezone.now().date()
        days_elapsed = (today - item.purchase_date).days
        years_elapsed = max(0.0, days_elapsed / 365.25)

        if years_elapsed >= useful_life:
            current_value = residual_value
        else:
            depreciable_amount = purchase_price - residual_value
            annual_depreciation = depreciable_amount / useful_life
            current_value = max(residual_value, purchase_price - (annual_depreciation * years_elapsed))

        return Response({
            "item_id": str(item.id),
            "item_name": item.name,
            "purchase_price": purchase_price,
            "purchase_date": item.purchase_date,
            "useful_life_years": useful_life,
            "residual_value": residual_value,
            "years_elapsed": round(years_elapsed, 2),
            "current_value": round(current_value, 2),
            "currency": item.currency
        })
