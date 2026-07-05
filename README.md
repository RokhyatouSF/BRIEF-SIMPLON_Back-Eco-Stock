# Eco-Stock

Eco-Stock est une API Django REST Framework pour gerer des entrepots et les produits qui y sont stockes. Le projet permet de creer, consulter, modifier et supprimer des entrepots, puis de rattacher des produits a ces entrepots avec une quantite, une date d'expiration et un statut.

## Fonctionnalites

- Gestion des entrepots: nom, localisation et capacite.
- Gestion des produits: nom, quantite, date d'expiration et statut.
- Liaison entre un produit et son entrepot.
- Interface d'administration Django pour gerer les donnees.
- API REST browsable via Django REST Framework.

## Technologies

- Python 3.12
- Django 6.0.6
- Django REST Framework 3.17.1
- SQLite pour la base de donnees locale

## Structure du projet

```text
Eco-Stock/
├── apps/
│   ├── admin.py          # Configuration de l'administration Django
│   ├── models.py         # Modeles Warehouse et Product
│   ├── serializers.py    # Transformation des modeles en JSON
│   ├── urls.py           # Routes API de l'application
│   └── views.py          # ViewSets CRUD de l'API
├── config/
│   ├── settings.py       # Configuration globale Django
│   └── urls.py           # Routes principales du projet
├── manage.py             # Commandes Django
├── db.sqlite3            # Base SQLite locale
├── requirements.txt      # Dependances Python
└── README.md
```

## Installation

1. Creer et activer un environnement virtuel:

```bash
python -m venv venv
source venv/bin/activate
```

2. Installer les dependances:

```bash
pip install -r requirements.txt
```

3. Configurer les variables d'environnement locales:

```bash
cp .env.example .env
```

Le fichier `.env` ne doit pas etre envoye sur GitHub. Pour l'instant, le projet lit les variables depuis l'environnement systeme. Vous pouvez les exporter dans votre terminal:

```bash
export DJANGO_SECRET_KEY="change-this-secret-key"
export DJANGO_DEBUG=True
export DJANGO_ALLOWED_HOSTS="127.0.0.1,localhost"
```

4. Appliquer les migrations:

```bash
python manage.py migrate
```

5. Lancer le serveur:

```bash
python manage.py runserver
```

Le projet sera disponible sur `http://127.0.0.1:8000/`.

## Endpoints API

| Methode | URL | Description |
| --- | --- | --- |
| GET | `/warehouse/` | Liste tous les entrepots |
| POST | `/warehouse/` | Cree un entrepot |
| GET | `/warehouse/{id}/` | Affiche un entrepot |
| PUT/PATCH | `/warehouse/{id}/` | Modifie un entrepot |
| DELETE | `/warehouse/{id}/` | Supprime un entrepot |
| GET | `/products/` | Liste tous les produits |
| POST | `/products/` | Cree un produit |
| GET | `/products/{id}/` | Affiche un produit |
| PUT/PATCH | `/products/{id}/` | Modifie un produit |
| DELETE | `/products/{id}/` | Supprime un produit |

## Exemples de donnees

Creation d'un entrepot:

```json
{
  "nom": "Entrepot Dakar",
  "location": "Dakar",
  "capacite": 500
}
```

Creation d'un produit:

```json
{
  "warehouse_id": 1,
  "nom": "Riz local",
  "quantity": 100,
  "expiration_date": "2026-12-31",
  "status": "disponible"
}
```

Les statuts possibles pour un produit sont:

- `disponible`
- `reserve`
- `perime`

## Administration

Pour utiliser l'interface d'administration:

```bash
python manage.py createsuperuser
python manage.py runserver
```

Ensuite, ouvrir `http://127.0.0.1:8000/admin/`.

## Commandes utiles

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
python manage.py test
```

## Notes importantes

- `DEBUG=True` est adapte au developpement local, mais doit etre desactive en production.
- La cle `SECRET_KEY` doit venir de la variable d'environnement `DJANGO_SECRET_KEY` pour un deploiement public.
- SQLite convient pour tester et apprendre Django; pour une production, il vaut mieux configurer une base comme PostgreSQL.
