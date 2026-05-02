from django.contrib import admin
from .models import Product, Order


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'points_required', 'stock', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'description']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['student', 'product', 'status', 'created_at', 'shipped_at']
    list_filter = ['status', 'created_at']
    search_fields = ['student__user__username', 'student__user__real_name', 'product__name']
    raw_id_fields = ['student', 'product']
