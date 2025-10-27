# web/admin.py
from django.contrib import admin
from .models import Product

# ONLY register the model, NO object creation
admin.site.register(Product)
# Repeat for other products
# class ProductAdmin(admin.ModelAdmin):
#     list_display = ('name', 'price', 'category')
#     search_fields = ('name', 'description')