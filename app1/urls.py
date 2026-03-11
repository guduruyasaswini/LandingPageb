from django.urls import path
from . import views

urlpatterns = [
    path('api/product-booking/', views.product_booking, name='product_booking'),
]