from django.db import models


# ================= CATEGORY =================
class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"


# ================= SUB CATEGORY =================
class SubCategory(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="subcategories"
    )
    name = models.CharField(max_length=50)
    slug = models.SlugField()

    class Meta:
        unique_together = ("category", "slug")
        ordering = ("name",)

    def __str__(self):
        return f"{self.category.name} → {self.name}"


# ================= PRODUCT =================
class Product(models.Model):
    subcategory = models.ForeignKey(
        SubCategory,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    sale_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    # ================= STATUS =================
    is_new = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    is_out_of_stock = models.BooleanField(default=False)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    # ================= PRICE =================
    @property
    def current_price(self):
        """
        Returns sale price if available,
        otherwise regular price.
        """
        if self.sale_price is not None:
            return self.sale_price

        return self.price

    @property
    def is_on_sale(self):
        """
        Returns True when product has a sale price.
        """
        return self.sale_price is not None

    # ================= CATEGORY =================
    @property
    def category(self):
        """
        Allows easy access:
        product.category
        instead of:
        product.subcategory.category
        """
        return self.subcategory.category

    def __str__(self):
        return self.name

    class Meta:
        ordering = ("-created_at",)