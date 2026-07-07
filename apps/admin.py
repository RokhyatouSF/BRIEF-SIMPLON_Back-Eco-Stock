from django.contrib import admin
from .models import Product, Warehouse


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface d'administration Django pour les entrepôts.
    """

    list_display = ("id", "nom", "localisation", "capacite")
    search_fields = ("nom", "localisation")
    list_filter = ("localisation",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface d'administration Django pour les produits.
    """

    list_display = ("id", "nom", "quantite", "etat", "date_expiration", "warehouse")
    search_fields = ("nom",)
    list_filter = ("etat", "date_expiration", "warehouse")
