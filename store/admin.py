from django.contrib import admin
from .models import Product, Customer, Cart, Order, OrderItem

admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Cart)
admin.site.register(Order)
admin.site.register(OrderItem)
