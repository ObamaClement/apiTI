"""
Models Module
=============
Modèles SQLAlchemy pour la base de données PostgreSQL/PostGIS.
"""

from app.core.database import Base

# Modèles indépendants
from app.models.region import Region
from app. models.filiere import Filiere
from app.models.source_donnees import SourceDonnees
from app.models.zone_halieutique import ZoneHalieutique

# Modèles avec clés étrangères (niveau 1)
from app.models.departement import Departement
from app.models.categorie_produit import CategorieProduit
from app.models.bassin_production import BassinProduction

# Modèles avec clés étrangères (niveau 2)
from app.models.commune import Commune
from app.models. produit import Produit
from app.models.infrastructure import Infrastructure

# Modèle principal
from app.models.production import Production

# Table de liaison
from app.models.bassin_commune import BassinCommune

# Liste de tous les modèles
__all__ = [
    "Base",
    # Indépendants
    "Region",
    "Filiere",
    "SourceDonnees",
    "ZoneHalieutique",
    # Niveau 1
    "Departement",
    "CategorieProduit",
    "BassinProduction",
    # Niveau 2
    "Commune",
    "Produit",
    "Infrastructure",
    # Principal
    "Production",
    # Liaison
    "BassinCommune",
]