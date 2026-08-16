from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

from products.views import (
    index_page,
    mens_page,
    womens_page,
    kids_page,
    add_to_cart,
    cart_view,
    increase_qty,
    decrease_qty,
    remove_from_cart,
    product_detail,
    search,
)


urlpatterns = [

    # ================= ADMIN =================
    path("admin/", admin.site.urls),

    # ================= HOME =================
    path("", index_page, name="index_pg"),

    # ================= PRODUCTS =================
    path("mens/", mens_page, name="mens_pg"),
    path("womens/", womens_page, name="womens_pg"),
    path("kids/", kids_page, name="kids_pg"),

    # ================= PRODUCT DETAIL =================
    path(
        "product/<int:id>/",
        product_detail,
        name="product_detail"
    ),

    # ================= SEARCH =================
    path(
        "search/",
        search,
        name="search"
    ),

    # ================= CART =================
    path(
        "add-to-cart/<int:id>/",
        add_to_cart,
        name="add_to_cart"
    ),

    path(
        "cart/",
        cart_view,
        name="cart_pg"
    ),

    path(
        "cart/increase/<int:id>/",
        increase_qty,
        name="increase_qty"
    ),

    path(
        "cart/decrease/<int:id>/",
        decrease_qty,
        name="decrease_qty"
    ),

    path(
        "cart/remove/<int:id>/",
        remove_from_cart,
        name="remove_from_cart"
    ),

    # ================= USER APP =================
    path("", include("user_app.urls")),
]


# ================= MEDIA =================

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )