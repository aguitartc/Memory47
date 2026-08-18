from django.contrib import admin
from .models import Item, MovementHistory


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'workspace', 'category', 'status', 'current_location', 'purchase_price')
    search_fields = ('name', 'code', 'description', 'supplier', 'invoice_ref')
    list_filter = ('workspace', 'status', 'category', 'is_container')


@admin.register(MovementHistory)
class MovementHistoryAdmin(admin.ModelAdmin):
    list_display = ('item', 'previous_location', 'new_location', 'timestamp', 'responsible')
    search_fields = ('item__name', 'comment', 'reason')
    list_filter = ('timestamp',)
