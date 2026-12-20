from django.shortcuts import render
from .models import Product


def home_page_view(request):
    products = Product.objects.select_related('category', 'brand').all()
    return render(request, 'catalog/pages/index.html', {'products': products})
