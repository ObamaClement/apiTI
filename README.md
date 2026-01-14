# Cameroon Web-Mapping API (FastAPI)

API REST moderne pour la cartographie des bassins de production du Cameroun (Agriculture, Élevage, Pêche).

## 🚀 Installation

```bash
# Cloner le repository
git clone <repository-url>
cd cameroun-webmapping-api

# Créer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt

# Configurer les variables d'environnement
cp .env.example .env
# Éditer .env avec vos paramètres

# Initialiser la base de données
alembic upgrade head

# Lancer le serveur
uvicorn main:app --reload
```

## 📚 Documentation API

Une fois le serveur lancé, accédez à :
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

L'API expose 68 endpoints répartis en 9 catégories :
- Divisions administratives (régions, départements, communes)
- Filières et produits
- Productions
- Bassins de production
- Zones halieutiques
- Infrastructures
- Sources de données
- Endpoints cartographiques (GeoJSON)
- Statistiques

## 🧪 Tests

```bash
# Tests unitaires
pytest tests/unit/ -v

# Tests d'intégration
pytest tests/integration/ -v

# Tous les tests avec couverture
pytest --cov=app tests/
```

## 📁 Architecture

```
app/
├── core/         # Configuration et base de données
├── models/       # Modèles SQLAlchemy
├── schemas/      # Schémas Pydantic
├── repositories/ # Accès données (CRUD)
├── services/     # Logique métier
├── routers/      # Endpoints API
└── utils/        # Utilitaires
```

## 🛠️ Technologies

- **Framework:** FastAPI 0.109
- **ORM:** SQLAlchemy 2.0 + GeoAlchemy2
- **Base de données:** PostgreSQL + PostGIS
- **Validation:** Pydantic 2.5
- **Serveur:** Uvicorn
- **Tests:** Pytest

## 👥 Équipe

Projet 5GI - 2025-2026

## 📄 Licence

MIT
