from django.db import models


class Warehouse(models.Model):
    """
    Modèle représentant un magasin physique (lieu de stockage).
    """

    nom = models.CharField(max_length=100, help_text="Nom du magasin")
    localisation = models.CharField(max_length=255, help_text="Localisation du magasin")
    capacite = models.PositiveIntegerField(help_text="Capacité maximale de stockage du magasin")

    def __str__(self):
        return self.nom


class Product(models.Model):
    """
    Modèle représentant une denrée alimentaire stockée dans un magasin.
    """

    CHOIX_ETAT = [
        ("disponible", "Disponible"),
        ("reserve", "Réservé"),
        ("perime", "Périmé"),
    ]

    # Relation 1-N : Un produit appartient à un magasin (Warehouse)
    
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

    @property
    def actual_etat(self):
        from datetime import date
        if self.date_expiration and self.date_expiration < date.today():
            return "perime"
        return self.etat

    def save(self, *args, **kwargs):
        if self.nom:
            cleaned_name = " ".join(self.nom.split())
            if cleaned_name:
                self.nom = cleaned_name[0].upper() + cleaned_name[1:]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nom
