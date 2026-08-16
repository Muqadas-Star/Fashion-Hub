from django.contrib import admin
from products.models import Category, SubCategory, Product
from django.utils.html import format_html

# Register your models here.


# ================= SUBCATEGORY INLINE =================
class SubCategoryInline(admin.TabularInline):
    model = SubCategory
    extra = 1
    fields = ('name', 'slug')


# ================= CATEGORY ADMIN =================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {"slug": ("name",)}
    inlines = [SubCategoryInline]
    ordering = ('name',)


# ================= SUBCATEGORY ADMIN =================
@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'slug')
    list_filter = ('category',)
    search_fields = ('name', 'category__name')
    prepopulated_fields = {"slug": ("name",)}
    ordering = ('category', 'name')


# ================= PRODUCT ADMIN =================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'subcategory',
        'price',
        'is_on_sale',
        'is_new',
        'is_out_of_stock',
        'image_tag'
    )

    list_filter = (
        'subcategory__category',
        'subcategory',
        'is_new',
        'is_out_of_stock',
    )

    search_fields = (
        'name',
        'subcategory__name',
        'subcategory__category__name'
    )

    readonly_fields = ('image_preview',)

    ordering = ('-created_at',)

    # ================= IMAGE TAG =================
    def image_tag(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="70" style="border-radius:8px; object-fit:cover;" />',
                obj.image.url
            )
        return "No Image"

    image_tag.short_description = "Image"


    # ================= IMAGE PREVIEW (DETAIL PAGE) =================
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="200" style="border-radius:10px;" />',
                obj.image.url
            )
        return "No Image"

    image_preview.short_description = "Preview"