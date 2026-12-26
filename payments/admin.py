from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'order',
        'amount',
        'payment_method',
        'payment_status',
        'created_at'
    )

    search_fields = ('transaction_id', 'order__order_title')
    list_filter = ('payment_status', 'payment_method', 'created_at')