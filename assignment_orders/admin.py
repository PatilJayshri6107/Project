from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'order_title',
        'quantity',
        'status',
        'created_at'
    )

    search_fields = ('order_title', 'customer__name')
    list_filter = ('status', 'created_at')