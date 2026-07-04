from rest_framework import serializers
from .models import Warehouse, Product


class WarehouseSerializer(serializers.ModelSerializer):
    """Convertit les entrepots entre objets Django et donnees JSON."""

    class Meta:
        model = Warehouse
        fields = ('id', 'nom', 'location', 'capacite')
        read_only_fields = ('id',)


class ProductsSerializer(serializers.ModelSerializer):
    """Convertit les produits entre objets Django et donnees JSON."""

    class Meta:
        model = Product
        fields = ('id', 'warehouse_id', 'nom', 'quantity', 'expiration_date', 'status')
        read_only_fields = ('id',)
