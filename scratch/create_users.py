import os
import sys
import django

# Configurer l'environnement Django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

# Création/Mise à jour de l'utilisateur Rokhyatou
u1, created1 = User.objects.get_or_create(username='Rokhyatou')
u1.set_password('Rokhyatou')
u1.save()
if created1:
    print("Utilisateur Rokhyatou créé avec succès.")
else:
    print("Utilisateur Rokhyatou déjà existant, mot de passe réinitialisé.")

# Création/Mise à jour de l'utilisateur Anta
u2, created2 = User.objects.get_or_create(username='Anta')
u2.set_password('antandiaye')
u2.save()
if created2:
    print("Utilisateur Anta créé avec succès.")
else:
    print("Utilisateur Anta déjà existant, mot de passe réinitialisé.")
