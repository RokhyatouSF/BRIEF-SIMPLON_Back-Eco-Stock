from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, WarehouseViewSet

router = DefaultRouter()

# Le routeur genere automatiquement les endpoints REST:
# /warehouse/ pour les entrepots et /products/ pour les produits.
router.register('api/warehouses', WarehouseViewSet)
router.register('api/products', ProductViewSet)

urlpatterns = router.urls
