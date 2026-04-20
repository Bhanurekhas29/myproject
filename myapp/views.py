from django.shortcuts import render, get_object_or_404
from .models import Product, Category


def home(request):
    products   = Product.objects.filter(is_available=True).order_by('-created_at')
    categories = Category.objects.all()
    query      = request.GET.get('q', '').strip()
    cat_slug   = request.GET.get('category', '')

    if query:
        products = products.filter(name__icontains=query)
    if cat_slug:
        products = products.filter(category__slug=cat_slug)

    return render(request, 'myapp/home.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_cat': cat_slug,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    related = Product.objects.filter(
        category=product.category, is_available=True
    ).exclude(id=product.id)[:4]
    return render(request, 'myapp/product_detail.html', {
        'product': product,
        'related_products': related,
    })
