
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.customer_login, name='customer_login'),
    path('account/', views.customer_account, name='customer_account'),
    path('logout/', views.customer_logout, name='customer_logout'),
]
