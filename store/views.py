from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Product
# Create your views here.
def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})
def about(request):
    return render(request, 'about.html', {})
def product(request, pk):
    product = get_object_or_404(Product, id=pk)
    return render(request, 'product.html', {'product': product})