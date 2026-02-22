from django.db import models

class Product (models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(null=True, blank=True, default="123")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/", null=True)
    # category =models.ForeignKey("Category", on_delete=models.CASCADE, related_name="products")
    
    def __str__(self):
        return f"{self.id} - {self.name}"

# class Category(models.Model):
#     name = models.CharField(max_length=50)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="category")
    
#     def __str__(self):
#         return self.name
