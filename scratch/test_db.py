import os
import sys
import django

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.models import Warehouse, Product
from datetime import date

# Run migrations
from django.core.management import call_command
call_command('migrate', verbosity=1)

# Test creating objects
w1 = Warehouse.objects.create(nom="Entrepo A", location="Paris", capacite=100)
w2 = Warehouse.objects.create(nom="Entrepo B", location="Lyon", capacite=50)

p = Product.objects.create(warehouse_id=w1, nom="Tomates", quantity=10, expiration_date=date(2026, 8, 8), status="disponible")
print("Product created successfully:", p)

try:
    print("Testing move logic assignment...")
    # This simulates views.py line: product.warehouse = warehouse
    p.warehouse = w2
    p.save(update_fields=['warehouse'])
    print("Move succeeded!")
except Exception as e:
    import traceback
    print("Move failed with exception:")
    traceback.print_exc()
