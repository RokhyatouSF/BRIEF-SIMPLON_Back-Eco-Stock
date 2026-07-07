from rest_framework import serializers
from .models import Warehouse, Product


class WarehouseSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour convertir les objets Warehouse en JSON et vice-versa.
    """

    class Meta:
        model = Warehouse
        fields = ('id', 'nom', 'localisation', 'capacite')
        read_only_fields = ('id',)


class ProductsSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour convertir les objets Product en JSON et vice-versa.
    """

    class Meta:
        model = Product
        fields = ('id', 'warehouse', 'nom', 'quantite', 'date_expiration', 'etat')
        read_only_fields = ('id',)
