from django.contrib import admin
from .models import Location


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'workspace', 'parent', 'location_type', 'is_active')
    search_fields = ('name', 'code', 'description')
    list_filter = ('workspace', 'is_active', 'location_type')
