from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from .models import Product, Warehouse
from .serializers import ProductsSerializer, WarehouseSerializer


class WarehouseViewSet(ModelViewSet):
    """API CRUD pour consulter, creer, modifier et supprimer les entrepots."""

    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['get'])
    def audit(self, request, pk=None):
        warehouse = self.get_object()
        products = warehouse.products.all()
        return Response({
            "warehouse_id": warehouse.id,
            "warehouse": warehouse.nom,
            "total_products": products.count(),
            "total_quantity": sum(product.quantity for product in products),
        })


class ProductViewSet(ModelViewSet):
    """API CRUD pour gerer les produits associes aux entrepots."""

    queryset = Product.objects.all()
    serializer_class = ProductsSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['post'])
    def vendre(self, request, pk=None):
        product = self.get_object()
        if product.quantity <= 0:
            return Response(
                {"message": "Stock insuffisant"},
                status=status.HTTP_400_BAD_REQUEST
            )

        product.quantity -= 1
        product.save(update_fields=['quantity'])
        return Response({"message": "Produit vendu", "quantity": product.quantity})

    @action(detail=True, methods=['post'])
    def move(self, request, pk=None):
        product = self.get_object()
        if product.status == "perime":
            return Response(
                {"message": "Impossible de transferer un produit perime"},
                status=status.HTTP_400_BAD_REQUEST
            )

        warehouse_id = request.data.get("warehouse_id")
        if not warehouse_id:
            return Response(
                {"message": "Le champ warehouse_id est obligatoire"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            warehouse = Warehouse.objects.get(pk=warehouse_id)
        except Warehouse.DoesNotExist:
            return Response(
                {"message": "Entrepot introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        product.warehouse = warehouse
        product.save(update_fields=['warehouse'])
        return Response({
            "message": "Produit transfere",
            "product_id": product.id,
            "warehouse_id": warehouse.id,
        })
