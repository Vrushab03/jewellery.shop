from django.shortcuts import render
from django.http import JsonResponse
from .models import Product

def home(request):
    return render(request, "index.html")

def product_list(request):
    products = Product.objects.filter(is_active=True)
    data = []

    for p in products:
        data.append({
            "id": p.id,
            "name": p.name,
            "price": str(p.price),
            "description": p.description,
            "image": p.image.url if p.image else None,
            "stock": p.stock
        })

    return JsonResponse(data, safe=False)
