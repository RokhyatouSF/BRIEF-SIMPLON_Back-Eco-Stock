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

    def validate(self, data):
        nom = data.get('nom')
        
        # 1. Normaliser le nom pour la validation
        if nom:
            cleaned_name = " ".join(nom.split())
            if cleaned_name:
                nom = cleaned_name[0].upper() + cleaned_name[1:]
                data['nom'] = nom
                
        return data

    def create(self, validated_data):
        nom = validated_data.get('nom')
        warehouse = validated_data.get('warehouse')
        date_expiration = validated_data.get('date_expiration')
        quantite = validated_data.get('quantite', 0)
        
        # Rechercher un produit existant avec le même nom (insensible à la casse)
        # ET la même date d'expiration dans le même magasin
        existing_product = Product.objects.filter(
            warehouse=warehouse,
            nom__iexact=nom,
            date_expiration=date_expiration
        ).first()
        
        if existing_product:
            # Si le produit existe déjà avec la même date, on fusionne les quantités
            existing_product.quantite += quantite
            existing_product.save(update_fields=['quantite'])
            return existing_product
            
        # Sinon, on crée un nouveau produit
        return super().create(validated_data)

    def update(self, instance, validated_data):
        nom = validated_data.get('nom', instance.nom)
        warehouse = validated_data.get('warehouse', instance.warehouse)
        date_expiration = validated_data.get('date_expiration', instance.date_expiration)
        quantite = validated_data.get('quantite', instance.quantite)
        
        # Si on modifie le produit de façon à ce qu'il corresponde à un autre produit existant
        # (même nom et même date d'expiration, mais d'un ID différent)
        existing_product = Product.objects.filter(
            warehouse=warehouse,
            nom__iexact=nom,
            date_expiration=date_expiration
        ).exclude(pk=instance.pk).first()
        
        if existing_product:
            # Fusion : on ajoute la quantité du produit en cours à l'autre produit existant
            # et on supprime le produit en cours.
            existing_product.quantite += quantite
            existing_product.save(update_fields=['quantite'])
            instance.delete()
            return existing_product
            
        return super().update(instance, validated_data)

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['etat'] = instance.actual_etat
        return representation
