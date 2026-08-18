from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'workspace', 'timestamp', 'item', 'location', 'responsible')
    search_fields = ('description',)
    list_filter = ('workspace', 'event_type', 'timestamp')
