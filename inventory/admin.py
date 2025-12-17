from django.contrib import admin
from .models import Category, Product

# Nice display in admin
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'quantity', 'price']
    list_filter = ['category']
    search_fields = ['name']

# If you prefer the simple way (also works:
# admin.site.register(Category)
# admin.site.register(Product)