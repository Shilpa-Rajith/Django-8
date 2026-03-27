from django.urls import path
from .views import home, products, product_detail

urlpatterns = [
    path('', home, name='home'),
    path('products/', products, name='products'),
    path('products/<int:id>/', product_detail, name='product_detail'),
]
