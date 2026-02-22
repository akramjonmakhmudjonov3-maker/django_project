from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description", "price")
    search_fields = ("name", "price")
    list_filter = ("price","name")
    fieldsets = (
        ("Main info", {"fields": ("name", "description")}),
        ("Price info", {"fields": ("price", "image")}),
    )
ordering = ("id",)


admin.site.register(Product, ProductAdmin)




# admin.site.register(Product, ProductAdmin)
# admin.site.register(Category)
