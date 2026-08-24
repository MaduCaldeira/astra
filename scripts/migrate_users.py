import os
import sys
import sqlite3

# Ensure project base on path and Django settings available
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'astra_django.settings')
import django
django.setup()

from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

OLD_DB = os.path.join(BASE_DIR, 'usuarios.db')

if not os.path.exists(OLD_DB):
    print('ℹ️  Arquivo usuarios.db não encontrado — nada a migrar.')
    sys.exit(0)

conn = sqlite3.connect(OLD_DB)
cur = conn.cursor()

cur.execute("SELECT usuario, email, senha, data_cadastro FROM usuarios")
rows = cur.fetchall()

count = 0
for usuario, email, senha, data_cadastro in rows:
    if User.objects.filter(username=usuario).exists():
        print(f"⚠️ Usuário existente, pulando: {usuario}")
        continue
    # Criar usuário com senha inutilizável; força reset via 'esqueci minha senha'
    user = User.objects.create(username=usuario, email=email or '')
    user.set_unusable_password()
    # tentar preservar data de cadastro como date_joined
    try:
        user.date_joined = timezone.datetime.fromisoformat(data_cadastro)
    except Exception:
        pass
    user.save()
    count += 1
    print(f"✓ Migrado: {usuario}")

print(f"Migração concluída. {count} usuários importados com senha inutilizável.")
conn.close()
