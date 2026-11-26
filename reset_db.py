"""
Script para resetar o banco PostgreSQL e recriar todas as tabelas.
Uso: python reset_db.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.db import connection

print("Removendo todas as tabelas do schema public...")

with connection.cursor() as cursor:
    # Remove todas as tabelas em cascata
    cursor.execute("""
        DO $$ DECLARE
            r RECORD;
        BEGIN
            FOR r IN (SELECT tablename FROM pg_tables WHERE schemaname = 'public') LOOP
                EXECUTE 'DROP TABLE IF EXISTS ' || quote_ident(r.tablename) || ' CASCADE';
            END LOOP;
        END $$;
    """)

print("Tabelas removidas com sucesso!")
print("Agora rode: python manage.py migrate")
