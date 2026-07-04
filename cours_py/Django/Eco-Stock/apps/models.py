from django.db import models


class Warehouse(models.Model):
    """Lieu de stockage physique utilise pour ranger des produits."""

    nom = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    capacite = models.PositiveIntegerField()

    def __str__(self):
        return self.nom


class Product(models.Model):
    """Produit stocke dans un entrepot avec sa quantite et son etat."""

    STATUS_CHOICES = [
        ("disponible", "Disponible"),
        ("reserve", "Reserve"),
        ("perime", "Perime"),
    ]

    warehouse_id = models.ForeignKey(
        Warehouse,
        on_delete=models.CASCADE,
        related_name="products"
    )

    nom = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    expiration_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="disponible"
    )

    def __str__(self):
        return self.nom
