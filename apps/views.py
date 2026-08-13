from datetime import date
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from .models import Product, Warehouse
from .serializers import ProductsSerializer, WarehouseSerializer


class WarehouseViewSet(ModelViewSet):
    """
    API CRUD pour consulter, créer, modifier et supprimer les magasins.
    Seuls les utilisateurs authentifiés peuvent modifier (créer/éditer/supprimer).
    """

    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    @action(detail=True, methods=['get'])
    def audit(self, request, pk=None):
        """
        Action personnalisée permettant d'auditer un magasin spécifique.
        Retourne le nombre total de produits distincts et la quantité physique globale.
        URL: GET /api/warehouses/{id}/audit/
        """
        warehouse = self.get_object()
        products = warehouse.products.all()
        return Response({
            "magasin_id": warehouse.id,
            "magasin_nom": warehouse.nom,
            "total_produits": products.count(),
            "quantite_totale": sum(product.quantite for product in products),
            "produits": [
                {
                    "id": product.id,
                    "nom": product.nom,
                    "quantite": product.quantite,
                    "etat": product.actual_etat,
                    "date_expiration": product.date_expiration.isoformat() if product.date_expiration else None
                }
                for product in products
            ]
        })


class ProductViewSet(ModelViewSet):
    """
    API CRUD pour gérer les produits associés aux magasins.
    Seuls les utilisateurs authentifiés peuvent modifier le stock.
    """

    queryset = Product.objects.all()
    serializer_class = ProductsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    @action(detail=True, methods=['post'])
    def vendre(self, request, pk=None):
        """
        Action personnalisée pour simuler la vente d'une unité de produit.
        Diminue la quantité de 1 si le stock est disponible.
        URL: POST /api/products/{id}/vendre/
        """
        product = self.get_object()
        if product.actual_etat == "perime":
            return Response(
                {"message": "Impossible de vendre un produit périmé"},
                status=status.HTTP_400_BAD_REQUEST
            )
        if product.quantite <= 0:
            return Response(
                {"message": "Stock insuffisant"},
                status=status.HTTP_400_BAD_REQUEST
            )

        product.quantite -= 1
        product.save(update_fields=['quantite'])
        return Response({
            "message": "Produit vendu",
            "quantite": product.quantite
        })

    @action(detail=True, methods=['post'])
    def move(self, request, pk=None):
        """
        Action personnalisée pour transférer un produit d'un magasin à un autre.
        Le transfert est possible même si le produit est périmé.
        URL: POST /api/products/{id}/move/
        """
        product = self.get_object()

        warehouse_id = request.data.get("warehouse_id")
        if not warehouse_id:
            return Response(
                {"message": "Le champ warehouse_id est obligatoire"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            target_warehouse = Warehouse.objects.get(pk=warehouse_id)
        except Warehouse.DoesNotExist:
            return Response(
                {"message": "Magasin cible introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Transfert du magasin
        product.warehouse = target_warehouse
        product.save(update_fields=['warehouse'])

        return Response({
            "message": "Produit transféré avec succès",
            "produit_id": product.id,
            "nouveau_magasin_id": target_warehouse.id,
        })
