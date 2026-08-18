from rest_framework import serializers
from .models import DepreciationRule


class DepreciationRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepreciationRule
        fields = ['id', 'workspace', 'category', 'useful_life_years', 'residual_value_percentage']
        read_only_fields = ['id']
