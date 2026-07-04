from rest_framework.viewsets import ModelViewSet
from .models import Product, Warehouse
from .serializers import ProductsSerializer, WarehouseSerializer


class WarehouseViewSet(ModelViewSet):
    """API CRUD pour consulter, creer, modifier et supprimer les entrepots."""

    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer


class ProductViewSet(ModelViewSet):
    """API CRUD pour gerer les produits associes aux entrepots."""

    queryset = Product.objects.all()
    serializer_class = ProductsSerializer
