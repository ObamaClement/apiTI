# Configuration de la Base de Données

## Prérequis

- PostgreSQL 14+
- Extension PostGIS

## Installation PostGIS

```bash
# Ubuntu/Debian
sudo apt-get install postgresql-14 postgresql-14-postgis-3

# macOS
brew install postgresql postgis

# Windows
# Télécharger depuis https://postgis.net/windows_downloads/
```

## Création de la base

```sql
CREATE DATABASE cameroon_webmapping;
\c cameroon_webmapping
CREATE EXTENSION postgis;
```

## Migrations

```bash
# Initialiser Alembic (première fois)
alembic init alembic

# Créer une migration
alembic revision --autogenerate -m "Description"

# Appliquer les migrations
alembic upgrade head

# Revenir en arrière
alembic downgrade -1
```

## Variables d'environnement

Copier `.env.example` vers `.env` et configurer:

```
DATABASE_URL=postgresql://user:password@localhost:5432/cameroon_webmapping
```
