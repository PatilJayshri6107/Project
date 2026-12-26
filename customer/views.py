
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Customer


def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        contact_number = request.POST.get('contact_number')

        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('register')

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        Customer.objects.create(
            name=name,
            email=email,
            password='',
            contact_number=contact_number
        )

        login(request, user)
        return redirect('customer_account')

    return render(request, 'customer/register.html')


def customer_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('customer_account')

        messages.error(request, 'Invalid email or password.')

    return render(request, 'customer/login.html')


@login_required
def customer_account(request):
    customer, created = Customer.objects.get_or_create(
        email=request.user.email,
        defaults={
            'name': request.user.username,
            'password': '',
            'contact_number': ''
        }
    )

    return render(
        request,
        'customer/account.html',
        {'customer': customer}
    )


def customer_logout(request):
    logout(request)
    return redirect('home')
