"""
Services Module
===============
Couche de logique métier. 
Les services orchestrent les appels aux repositories et appliquent les règles métier.
"""

# Services simples
from app.services.region import region_service, RegionService
from app.services. filiere import filiere_service, FiliereService
from app.services.source_donnees import source_donnees_service, SourceDonneesService

# Services avec relations
from app. services.departement import departement_service, DepartementService
from app.services.categorie_produit import categorie_produit_service, CategorieProduitService
from app.services.zone_halieutique import zone_halieutique_service, ZoneHalieutiqueService
from app.services.bassin_production import bassin_production_service, BassinProductionService

# Services complexes
from app. services.commune import commune_service, CommuneService
from app.services.produit import produit_service, ProduitService
from app.services.infrastructure import infrastructure_service, InfrastructureService
from app.services.production import production_service, ProductionService

# Services transversaux
from app.services.statistiques import statistiques_service, StatistiquesService
from app.services.geojson import geojson_service, GeoJSONService


__all__ = [
    # Simples
    "region_service",
    "RegionService",
    "filiere_service",
    "FiliereService",
    "source_donnees_service",
    "SourceDonneesService",
    # Relations
    "departement_service",
    "DepartementService",
    "categorie_produit_service",
    "CategorieProduitService",
    "zone_halieutique_service",
    "ZoneHalieutiqueService",
    "bassin_production_service",
    "BassinProductionService",
    # Complexes
    "commune_service",
    "CommuneService",
    "produit_service",
    "ProduitService",
    "infrastructure_service",
    "InfrastructureService",
    "production_service",
    "ProductionService",
    # Transversaux
    "statistiques_service",
    "StatistiquesService",
    "geojson_service",
    "GeoJSONService",
]