from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'price', 'quantity', 'is_published', 'created_at']
    list_filter = ['is_published', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'owner__email']
    ordering = ['-created_at']
    readonly_fields = ['id', 'created_at', 'updated_at']

    fieldsets = (
        (None, {'fields': ('title', 'description', 'owner')}),
        ('Pricing', {'fields': ('price', 'quantity')}),
        ('Status', {'fields': ('is_published', 'is_active')}),
        ('Metadata', {'fields': ('id', 'created_at', 'updated_at')}),
    )