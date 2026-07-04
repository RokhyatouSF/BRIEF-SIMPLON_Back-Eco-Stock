from django.contrib import admin
from .models import Product, Warehouse


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    """Configuration d'affichage des entrepots dans l'administration Django."""

    list_display = ("id", "nom", "location", "capacite")
    search_fields = ("nom", "location")
    list_filter = ("location",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Configuration d'affichage des produits dans l'administration Django."""

    list_display = ("id", "nom", "quantity", "status", "expiration_date", "warehouse_id")
    search_fields = ("nom",)
    list_filter = ("status", "expiration_date", "warehouse_id")
