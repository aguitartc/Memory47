from django.contrib import admin
from .models import DepreciationRule


@admin.register(DepreciationRule)
class DepreciationRuleAdmin(admin.ModelAdmin):
    list_display = ('workspace', 'category', 'useful_life_years', 'residual_value_percentage')
    list_filter = ('workspace',)
