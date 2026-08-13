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
    # Création des utilisateurs de test
    test_user = User.objects.create_user(username='testuser', password='password123')
    user_rokhyatou = User.objects.create_user(username='Rokhyatou', password='Rokhyatou')
    user_anta = User.objects.create_user(username='Anta', password='antandiaye')
    print("Utilisateurs de test (testuser, Rokhyatou, Anta) créés.")

    # Création des magasins
    w_a = Warehouse.objects.create(nom="Magasin A", localisation="Dakar", capacite=100)
    w_b = Warehouse.objects.create(nom="Magasin B", localisation="Thiès", capacite=50)
    print(f"Magasins créés : {w_a} (capacité: {w_a.capacite}), {w_b} (capacité: {w_b.capacite})")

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
    print("Lecture publique des magasins : OK (Statut 200)")

    print("\n--- 3. Test de Restriction d'Écriture (Sans Auth) ---")
    response_post_anon = client.post('/api/warehouses/', {'nom': 'Magasin C', 'localisation': 'Saint-Louis', 'capacite': 30})
    assert response_post_anon.status_code == 401, f"L'accès anonyme en écriture devrait être interdit : {response_post_anon.status_code}"
    print("Création anonyme interdite : OK (Statut 401)")

    print("\n--- 4. Test d'Obtention de Token JWT et Auth ---")
    response_token = client.post('/api/token/', {'username': 'testuser', 'password': 'password123'})
    assert response_token.status_code == 200, f"Impossible d'obtenir un token : {response_token.status_code}"
    access_token = response_token.data['access']
    print("Obtention du token JWT : OK")

    # Configurer le client avec le token
    client.credentials(HTTP_AUTHORIZATION=f'Bearer {access_token}')

    print("\n--- 5. Test de Création de Magasin (Avec Auth) ---")
    response_post_auth = client.post('/api/warehouses/', {'nom': 'Magasin C', 'localisation': 'Saint-Louis', 'capacite': 30})
    assert response_post_auth.status_code == 201, f"Erreur création magasin : {response_post_auth.data}"
    print(f"Création magasin authentifié : OK (Créé : {response_post_auth.data['nom']})")

    print("\n--- 6. Test de l'action Métier : Audit de magasin ---")
    response_audit = client.get(f'/api/warehouses/{w_a.id}/audit/')
    assert response_audit.status_code == 200, f"Erreur lors de l'audit : {response_audit.status_code}"
    print("Audit de magasin retourné :", response_audit.data)
    assert response_audit.data['magasin_id'] == w_a.id
    assert response_audit.data['magasin_nom'] == w_a.nom
    assert response_audit.data['total_produits'] == 3, f"Attendu 3 produits distincts, reçu {response_audit.data['total_produits']}"
    assert response_audit.data['quantite_totale'] == 110, f"Attendu une quantité totale de 110, reçu {response_audit.data['quantite_totale']}"
    assert 'produits' in response_audit.data, "La clé 'produits' devrait être présente dans la réponse d'audit"
    assert len(response_audit.data['produits']) == 3, f"Attendu 3 produits détaillés, reçu {len(response_audit.data['produits'])}"
    # Vérification que le produit "Pommes fraîches" est bien dans la liste avec ses propriétés
    pommes_product = next((p for p in response_audit.data['produits'] if p['nom'] == "Pommes fraîches"), None)
    assert pommes_product is not None, "Le produit 'Pommes fraîches' devrait être dans le rapport d'audit"
    assert pommes_product['quantite'] == 80
    assert pommes_product['etat'] == 'disponible'
    
    # Vérification que le produit "Lait périmé par date" (créé comme 'disponible') a été mis à 'perime' car sa date est dépassée
    lait_product = next((p for p in response_audit.data['produits'] if p['nom'] == "Lait périmé par date"), None)
    assert lait_product is not None, "Le produit 'Lait périmé par date' devrait être dans le rapport d'audit"
    assert lait_product['quantite'] == 10
    assert lait_product['etat'] == 'perime', f"Le statut devrait être automatiquement périmé par date, mais reçu: {lait_product['etat']}"
    
    print("Validation des valeurs de l'audit et de la liste des produits (avec péremption dynamique) : OK")

    print("\n--- 7. Test de l'action Métier : Transfert de Produit (move) ---")
    # Cas 1: Transfert réussi (produit valide)
    response_move_ok = client.post(f'/api/products/{p_okay.id}/move/', {'warehouse_id': w_b.id})
    assert response_move_ok.status_code == 200, f"Le transfert valide a échoué : {response_move_ok.data}"
    assert response_move_ok.data['nouveau_magasin_id'] == w_b.id
    print("Transfert produit valide : OK (Statut 200)")
    p_okay.refresh_from_db()
    assert p_okay.warehouse.id == w_b.id, "Le produit n'a pas changé de magasin !"
    print("Vérification en base du transfert : OK")

    # Cas 2: Réussite du transfert d'un produit périmé par date
    response_move_expired_date = client.post(f'/api/products/{p_expired_by_date.id}/move/', {'warehouse_id': w_b.id})
    assert response_move_expired_date.status_code == 200, f"Le transfert de produit périmé par date a échoué : {response_move_expired_date.status_code}"
    p_expired_by_date.refresh_from_db()
    assert p_expired_by_date.warehouse.id == w_b.id, "Le produit périmé n'a pas changé de magasin !"
    print("Transfert produit périmé (par date) réussi : OK")

    # Cas 3: Réussite du transfert d'un produit périmé par statut
    response_move_expired_status = client.post(f'/api/products/{p_expired_by_status.id}/move/', {'warehouse_id': w_b.id})
    assert response_move_expired_status.status_code == 200, f"Le transfert de produit périmé par statut a échoué : {response_move_expired_status.status_code}"
    p_expired_by_status.refresh_from_db()
    assert p_expired_by_status.warehouse.id == w_b.id, "Le produit périmé n'a pas changé de magasin !"
    print("Transfert produit périmé (par statut) réussi : OK")

    print("\n--- 8. Test de l'action Métier : Vente de Produit (vendre) ---")
    # Cas 1: Échec de vente d'un produit périmé
    response_sell_expired = client.post(f'/api/products/{p_expired_by_status.id}/vendre/')
    assert response_sell_expired.status_code == 400, f"La vente d'un produit périmé a réussi ! {response_sell_expired.status_code}"
    print(f"Échec vente produit périmé : OK (Message reçu: {response_sell_expired.data['message']})")

    # Cas 2: Réussite de vente d'un produit valide
    p_okay.refresh_from_db()
    old_qty = p_okay.quantite
    response_sell_ok = client.post(f'/api/products/{p_okay.id}/vendre/')
    assert response_sell_ok.status_code == 200, f"La vente de produit valide a échoué : {response_sell_ok.status_code}"
    p_okay.refresh_from_db()
    assert p_okay.quantite == old_qty - 1, "La quantité de produit n'a pas diminué !"
    print("Vente produit valide : OK")

    print("\n--- 9. Test de Normalisation et Fusion par Date d'Expiration ---")
    # Cas 1: Fusion automatique si même nom et même date d'expiration dans le même magasin (Magasin B)
    p_okay.refresh_from_db()
    old_qty = p_okay.quantite
    
    response_merge = client.post('/api/products/', {
        'warehouse': w_b.id,
        'nom': '  POMMES fraîches  ',
        'quantite': 20,
        'date_expiration': p_okay.date_expiration.isoformat(),
        'etat': 'disponible'
    })
    assert response_merge.status_code in [200, 201], f"La fusion a échoué : {response_merge.status_code}"
    p_okay.refresh_from_db()
    assert p_okay.quantite == old_qty + 20, f"La quantité attendue est {old_qty + 20}, mais reçu {p_okay.quantite}"
    print("Fusion automatique des quantités (même nom + même date) : OK")

    # Cas 2: Création de lot séparé si date d'expiration différente
    response_diff_date = client.post('/api/products/', {
        'warehouse': w_b.id,
        'nom': 'Pommes fraîches',
        'quantite': 15,
        'date_expiration': (p_okay.date_expiration + timedelta(days=5)).isoformat(),
        'etat': 'disponible'
    })
    assert response_diff_date.status_code == 201, f"La création de lot séparé a échoué : {response_diff_date.status_code}"
    assert response_diff_date.data['id'] != p_okay.id, "Le nouveau lot devrait avoir un ID unique et distinct"
    print("Création de lots séparés avec dates différentes : OK")

    # Cas 3: Normalisation automatique du nom à la création
    response_norm = client.post('/api/products/', {
        'warehouse': w_a.id,
        'nom': '   banane   bio  ',
        'quantite': 50,
        'date_expiration': (date.today() + timedelta(days=10)).isoformat(),
        'etat': 'disponible'
    })
    assert response_norm.status_code == 201, f"La création avec normalisation a échoué : {response_norm.data}"
    assert response_norm.data['nom'] == "Banane bio", f"Attendu 'Banane bio', reçu '{response_norm.data['nom']}'"
    print("Normalisation automatique du nom : OK")

    print("\n=== TOUS LES TESTS DU BACKEND SONT CONFORMES ET RÉUSSIS AVEC SUCCÈS ! ===")

if __name__ == '__main__':
    run_tests()
