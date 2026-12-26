
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from customer.models import Customer
from .models import Order


@login_required
def create_order(request):
    if request.method == 'POST':
        customer = Customer.objects.get(
            email=request.user.email
        )

        Order.objects.create(
            customer=customer,
            order_title=request.POST.get('order_title'),
            description=request.POST.get('description'),
            quantity=request.POST.get('quantity')
        )

        return redirect('my_orders')

    return render(request, 'assignment_orders/create_order.html')


@login_required
def my_orders(request):
    customer = Customer.objects.get(
        email=request.user.email
    )

    orders = Order.objects.filter(
        customer=customer
    ).order_by('-created_at')

    return render(
        request,
        'assignment_orders/my_orders.html',
        {'orders': orders}
    )
