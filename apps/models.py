from django.db import models


class Warehouse(models.Model):
    """
    Modèle représentant un entrepôt physique (lieu de stockage).
    """

    nom = models.CharField(max_length=100, help_text="Nom de l'entrepôt")
    localisation = models.CharField(max_length=255, help_text="Localisation de l'entrepôt")
    capacite = models.PositiveIntegerField(help_text="Capacité maximale de stockage de l'entrepôt")

    def __str__(self):
        return self.nom


class Product(models.Model):
    """
    Modèle représentant une denrée alimentaire stockée dans un entrepôt.
    """

    CHOIX_ETAT = [
        ("disponible", "Disponible"),
        ("reserve", "Réservé"),
        ("perime", "Périmé"),
    ]

    # Relation 1-N : Un produit appartient à un entrepôt (Warehouse)
    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.CASCADE,
        related_name="products",
        help_text="Lieu de stockage ou se trouve le produit"
    )

    nom = models.CharField(max_length=100, help_text="Nom de la denrée alimentaire")
    quantite = models.PositiveIntegerField(help_text="Quantité en stock")
    date_expiration = models.DateField(help_text="Date limite de consommation / expiration")
    etat = models.CharField(
        max_length=20,
        choices=CHOIX_ETAT,
        default="disponible",
        help_text="État actuel du produit (disponible, réservé, périmé)"
    )

    def __str__(self):
        return self.nom
