
from django.db import models
from customer.models import Customer


class Order(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='content_orders'
    )

    order_title = models.CharField(max_length=200)

    description = models.TextField()

    quantity = models.PositiveIntegerField(default=1)

    status = models.CharField(
        max_length=50,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.order_title

class Service(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name