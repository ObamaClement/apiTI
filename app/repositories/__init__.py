"""
Repositories Module
===================
Couche d'accès aux données (requêtes SQL).
Chaque repository encapsule les opérations CRUD et les requêtes spécifiques pour une entité.
"""

# Repository de base
from app.repositories.base import BaseRepository

# Repositories simples
from app.repositories.region import region_repository, RegionRepository
from app.repositories.filiere import filiere_repository, FiliereRepository
from app.repositories. source_donnees import source_donnees_repository, SourceDonneesRepository

# Repositories avec relations simples
from app.repositories.departement import departement_repository, DepartementRepository
from app.repositories.categorie_produit import categorie_produit_repository, CategorieProduitRepository
from app.repositories.zone_halieutique import zone_halieutique_repository, ZoneHalieutiqueRepository
from app. repositories.bassin_production import bassin_production_repository, BassinProductionRepository

# Repositories complexes
from app.repositories.commune import commune_repository, CommuneRepository
from app.repositories.produit import produit_repository, ProduitRepository
from app.repositories.infrastructure import infrastructure_repository, InfrastructureRepository

# Repository production (le plus complexe)
from app.repositories.production import production_repository, ProductionRepository


__all__ = [
    # Base
    "BaseRepository",
    # Simples
    "region_repository",
    "RegionRepository",
    "filiere_repository",
    "FiliereRepository",
    "source_donnees_repository",
    "SourceDonneesRepository",
    # Relations simples
    "departement_repository",
    "DepartementRepository",
    "categorie_produit_repository",
    "CategorieProduitRepository",
    "zone_halieutique_repository",
    "ZoneHalieutiqueRepository",
    "bassin_production_repository",
    "BassinProductionRepository",
    # Complexes
    "commune_repository",
    "CommuneRepository",
    "produit_repository",
    "ProduitRepository",
    "infrastructure_repository",
    "InfrastructureRepository",
    # Production
    "production_repository",
    "ProductionRepository",
]