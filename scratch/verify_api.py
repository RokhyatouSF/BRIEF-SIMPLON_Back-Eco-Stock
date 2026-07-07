import os
import sys
import django
from datetime import date, timedelta

# Ajouter le chemin racine du projet
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from rest_framework.test import APIClient
from apps.models import Warehouse, Product

def run_tests():
    client = APIClient()

    # 1. Nettoyage de la base de données de test
    User.objects.all().delete()
    Warehouse.objects.all().delete()
    Product.objects.all().delete()

    print("--- 1. Création des données de test ---")
    # Création d'un utilisateur de test
    test_user = User.objects.create_user(username='testuser', password='password123')
    print("Utilisateur de test créé.")

    # Création des entrepôts
    w_a = Warehouse.objects.create(nom="Entrepôt A", localisation="Paris", capacite=100)
    w_b = Warehouse.objects.create(nom="Entrepôt B", localisation="Lyon", capacite=50)
    print(f"Entrepôts créés : {w_a} (capacité: {w_a.capacite}), {w_b} (capacité: {w_b.capacite})")

    # Création des produits
    # Produit non périmé
    p_okay = Product.objects.create(
        warehouse=w_a,
        nom="Pommes fraîches",
        quantite=80,
        date_expiration=date.today() + timedelta(days=10),
        etat="disponible"
    )
    # Produit périmé par date d'expiration
    p_expired_by_date = Product.objects.create(
        warehouse=w_a,
        nom="Lait périmé par date",
        quantite=10,
        date_expiration=date.today() - timedelta(days=1),
        etat="disponible"
    )
    # Produit périmé par statut
    p_expired_by_status = Product.objects.create(
        warehouse=w_a,
        nom="Yaourt périmé par statut",
        quantite=20,
        date_expiration=date.today() + timedelta(days=5),
        etat="perime"
    )
    print("Produits de test créés.")

    print("\n--- 2. Test d'Accès Public (Lecture Seule) ---")
    response_get = client.get('/api/warehouses/')
    assert response_get.status_code == 200, f"Erreur de lecture publique : {response_get.status_code}"
    print("Lecture publique des entrepôts : OK (Statut 200)")

    print("\n--- 3. Test de Restriction d'Écriture (Sans Auth) ---")
    response_post_anon = client.post('/api/warehouses/', {'nom': 'Entrepôt C', 'localisation': 'Marseille', 'capacite': 30})
    assert response_post_anon.status_code == 401, f"L'accès anonyme en écriture devrait être interdit : {response_post_anon.status_code}"
    print("Création anonyme interdite : OK (Statut 401)")

    print("\n--- 4. Test d'Obtention de Token JWT et Auth ---")
    response_token = client.post('/api/token/', {'username': 'testuser', 'password': 'password123'})
    assert response_token.status_code == 200, f"Impossible d'obtenir un token : {response_token.status_code}"
    access_token = response_token.data['access']
    print("Obtention du token JWT : OK")

    # Configurer le client avec le token
    client.credentials(HTTP_AUTHORIZATION=f'Bearer {access_token}')

    print("\n--- 5. Test de Création d'Entrepôt (Avec Auth) ---")
    response_post_auth = client.post('/api/warehouses/', {'nom': 'Entrepôt C', 'localisation': 'Marseille', 'capacite': 30})
    assert response_post_auth.status_code == 201, f"Erreur création entrepôt : {response_post_auth.data}"
    print(f"Création entrepôt authentifié : OK (Créé : {response_post_auth.data['nom']})")

    print("\n--- 6. Test de l'action Métier : Audit d'entrepôt ---")
    response_audit = client.get(f'/api/warehouses/{w_a.id}/audit/')
    assert response_audit.status_code == 200, f"Erreur lors de l'audit : {response_audit.status_code}"
    print("Audit d'entrepôt retourné :", response_audit.data)
    assert response_audit.data['total_produits'] == 3, f"Attendu 3 produits distincts, reçu {response_audit.data['total_produits']}"
    assert response_audit.data['quantite_totale'] == 110, f"Attendu une quantité totale de 110, reçu {response_audit.data['quantite_totale']}"
    print("Validation des valeurs de l'audit : OK")

    print("\n--- 7. Test de l'action Métier : Transfert de Produit (move) ---")
    # Cas 1: Transfert réussi (produit valide)
    response_move_ok = client.post(f'/api/products/{p_okay.id}/move/', {'warehouse_id': w_b.id})
    assert response_move_ok.status_code == 200, f"Le transfert valide a échoué : {response_move_ok.data}"
    print("Transfert produit valide : OK (Statut 200)")
    p_okay.refresh_from_db()
    assert p_okay.warehouse.id == w_b.id, "Le produit n'a pas changé d'entrepôt !"
    print("Vérification en base du transfert : OK")

    # Cas 2: Échec transfert si périmé par date
    response_move_expired_date = client.post(f'/api/products/{p_expired_by_date.id}/move/', {'warehouse_id': w_b.id})
    assert response_move_expired_date.status_code == 400, f"Le produit périmé par date a été transféré ! {response_move_expired_date.status_code}"
    print(f"Échec transfert produit périmé (par date) : OK (Message reçu: {response_move_expired_date.data['message']})")

    # Cas 3: Échec transfert si périmé par statut
    response_move_expired_status = client.post(f'/api/products/{p_expired_by_status.id}/move/', {'warehouse_id': w_b.id})
    assert response_move_expired_status.status_code == 400, f"Le produit périmé par statut a été transféré ! {response_move_expired_status.status_code}"
    print(f"Échec transfert produit périmé (par statut) : OK (Message reçu: {response_move_expired_status.data['message']})")

    print("\n=== TOUS LES TESTS DU BACKEND SONT CONFORMES ET RÉUSSIS AVEC SUCCÈS ! ===")

if __name__ == '__main__':
    run_tests()
