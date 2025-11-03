from django.contrib import admin
from .models import Product, ProductModel

admin.site.register(ProductModel)
admin.site.register(Product)
