from django.shortcuts import render, get_object_or_404
from .models import Product

def home(request):
    products = Product.objects.all()[:4]
    return render(request, 'store/home.html', {'products': products})


def products(request):
    query = request.GET.get('q')
    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()
    return render(request, 'store/products.html', {'products': products})


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {'product': product})
