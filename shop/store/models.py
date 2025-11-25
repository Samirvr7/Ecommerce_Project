from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200, blank=False, null=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=False, null=False)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)

    def product_image_upload_path(instance, filename):
        """ Store images in category-wise folders like 'products/fashion/image.jpg' """
        category_name = instance.category.name.lower() if instance.category else "uncategorized"
        return f"products/{category_name}/{filename}"

    image = models.ImageField(upload_to=product_image_upload_path, blank=True, null=True)

    class Meta:
        ordering = ['name']  # Products sorted by name

    def __str__(self):
        return self.name

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(blank=False, null=False)
    ordered_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-ordered_at']  # Orders sorted by latest first

    def __str__(self):
        return f"Order {self.id} - {self.product.name} (Qty: {self.quantity})"
