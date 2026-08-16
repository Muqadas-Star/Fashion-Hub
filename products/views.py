from django.shortcuts import render, redirect, get_object_or_404
from products.models import Category, SubCategory, Product


# ================= HOME =================
def index_page(request):
    products = Product.objects.filter(is_active=True).order_by('-created_at')[:8]

    return render(request, 'index.html', {
        'products': products,
    })


# ================= CATEGORY HELPER =================
def category_products(request, category_slug, template_name):
    category = get_object_or_404(
        Category,
        slug=category_slug
    )

    subcategories = SubCategory.objects.filter(
        category=category
    ).order_by('name')

    products = Product.objects.filter(
        subcategory__category=category,
        is_active=True
    ).select_related(
        'subcategory',
        'subcategory__category'
    ).order_by('-created_at')

    selected_sub = request.GET.get('subcategory')

    if selected_sub:
        products = products.filter(
            subcategory__slug=selected_sub,
            subcategory__category=category
        )

    return render(request, template_name, {
        'category': category,
        'subcategories': subcategories,
        'products': products,
        'selected_sub': selected_sub,
    })


# ================= MEN =================
def mens_page(request):
    return category_products(
        request,
        'mens',
        'mens.html'
    )


# ================= WOMEN =================
def womens_page(request):
    return category_products(
        request,
        'womens',
        'womens.html'
    )


# ================= KIDS =================
def kids_page(request):
    return category_products(
        request,
        'kids',
        'kids.html'
    )


# ================= ADD TO CART =================
def add_to_cart(request, id):

    product = get_object_or_404(
        Product,
        id=id,
        is_active=True
    )

    # Don't add out-of-stock products
    if product.is_out_of_stock:
        return redirect('cart_pg')

    cart = request.session.get('cart', {})

    # Quantity from form
    quantity = 1

    if request.method == 'POST':
        try:
            quantity = int(request.POST.get('quantity', 1))
        except (TypeError, ValueError):
            quantity = 1

    if quantity < 1:
        quantity = 1

    product_id = str(product.id)

    cart[product_id] = cart.get(product_id, 0) + quantity

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_pg')


# ================= CART =================
def cart_view(request):
    cart = request.session.get('cart', {})

    products = []
    total = 0

    product_ids = cart.keys()

    db_products = Product.objects.filter(id__in=product_ids)

    product_map = {str(p.id): p for p in db_products}

    for pid, qty in cart.items():

        product = product_map.get(pid)

        if product:
            # Sale price use karo agar product sale par hai
            if product.is_on_sale:
                price = product.sale_price
            else:
                price = product.price

            subtotal = price * qty

            products.append({
                'product': product,
                'quantity': qty,
                'price': price,
                'subtotal': subtotal
            })

            total += subtotal

    return render(request, 'cart.html', {
        'cart_items': products,
        'total': total
    })
# ================= REMOVE FROM CART =================
def remove_from_cart(request, id):

    cart = request.session.get('cart', {})

    cart.pop(str(id), None)

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_pg')


# ================= INCREASE QUANTITY =================
def increase_qty(request, id):

    cart = request.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:

        cart[product_id] += 1

    else:

        cart[product_id] = 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_pg')


# ================= DECREASE QUANTITY =================
def decrease_qty(request, id):

    cart = request.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:

        if cart[product_id] > 1:
            cart[product_id] -= 1
        else:
            cart.pop(product_id)

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_pg')


# ================= PRODUCT DETAIL =================
def product_detail(request, id):

    product = get_object_or_404(
        Product,
        id=id,
        is_active=True
    )

    return render(request, 'product-detail.html', {
        'product': product
    })


# ================= SEARCH =================
def search(request):

    query = request.GET.get('q', '').strip()

    results = Product.objects.filter(
        is_active=True
    ).select_related(
        'subcategory',
        'subcategory__category'
    )

    if query:
        results = results.filter(
            name__icontains=query
        )

    return render(request, 'search.html', {
        'results': results,
        'query': query,
    })


def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart = request.session.get('cart', {})

    quantity = int(request.POST.get('quantity', 1))

    cart[str(id)] = cart.get(str(id), 0) + quantity

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_pg')
