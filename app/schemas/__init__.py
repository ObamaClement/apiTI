"""
Schemas Module
==============
Schémas Pydantic pour la validation des données de l'API.
"""

# Schémas communs
from app.schemas.common import (
    PaginationParams,
    PaginationMeta,
    PaginatedResponse,
    FiltreTemporel,
    FiltreGeographique,
    FiltreProduction,
    TriParams,
    OrdreTriEnum,
    FormatExportEnum,
    MessageResponse,
    ErrorResponse,
    DeleteResponse,
    HealthCheck,
    APIInfo,
)

# Schémas GeoJSON
from app.schemas. geojson import (
    PointGeometry,
    MultiPointGeometry,
    LineStringGeometry,
    MultiLineStringGeometry,
    PolygonGeometry,
    MultiPolygonGeometry,
    Feature,
    FeatureCollection,
    BoundingBox,
    PointQuery,
)

# Schémas Region
from app.schemas.region import (
    RegionBase,
    RegionCreate,
    RegionUpdate,
    RegionResponse,
    RegionListResponse,
    RegionWithGeom,
)

# Schémas Filiere
from app.schemas.filiere import (
    FiliereBase,
    FiliereCreate,
    FiliereUpdate,
    FiliereResponse,
    FiliereListResponse,
)

# Schémas SourceDonnees
from app.schemas.source_donnees import (
    SourceDonneesBase,
    SourceDonneesCreate,
    SourceDonneesUpdate,
    SourceDonneesResponse,
    SourceDonneesListResponse,
)

# Schémas ZoneHalieutique
from app.schemas.zone_halieutique import (
    ZoneHalieutiqueBase,
    ZoneHalieutiqueCreate,
    ZoneHalieutiqueUpdate,
    ZoneHalieutiqueResponse,
    ZoneHalieutiqueListResponse,
    ZoneHalieutiqueWithGeom,
)

# Schémas Departement
from app.schemas.departement import (
    DepartementBase,
    DepartementCreate,
    DepartementUpdate,
    DepartementResponse,
    DepartementListResponse,
    DepartementWithRegion,
    DepartementWithGeom,
)

# Schémas CategorieProduit
from app. schemas.categorie_produit import (
    CategorieProduitBase,
    CategorieProduitCreate,
    CategorieProduitUpdate,
    CategorieProduitResponse,
    CategorieProduitListResponse,
    CategorieProduitWithFiliere,
)

# Schémas Commune
from app.schemas.commune import (
    CommuneBase,
    CommuneCreate,
    CommuneUpdate,
    CommuneResponse,
    CommuneListResponse,
    CommuneWithDepartement,
    CommuneWithGeom,
)

# Schémas Produit
from app.schemas.produit import (
    ProduitBase,
    ProduitCreate,
    ProduitUpdate,
    ProduitResponse,
    ProduitListResponse,
    ProduitWithCategorie,
)

# Schémas BassinProduction
from app.schemas.bassin_production import (
    BassinProductionBase,
    BassinProductionCreate,
    BassinProductionUpdate,
    BassinProductionResponse,
    BassinProductionListResponse,
    BassinProductionWithFiliere,
    BassinProductionWithGeom,
)

# Schémas Infrastructure
from app.schemas.infrastructure import (
    InfrastructureBase,
    InfrastructureCreate,
    InfrastructureUpdate,
    InfrastructureResponse,
    InfrastructureListResponse,
    InfrastructureWithCommune,
    InfrastructureWithGeom,
)

# Schémas Production
from app.schemas.production import (
    ProductionBase,
    ProductionCreate,
    ProductionUpdate,
    ProductionResponse,
    ProductionListResponse,
    ProductionWithRelations,
)

# Schémas BassinCommune
from app.schemas.bassin_commune import (
    BassinCommuneBase,
    BassinCommuneCreate,
    BassinCommuneUpdate,
    BassinCommuneResponse,
    BassinCommuneListResponse,
    BassinCommuneWithRelations,
)

# Schémas Statistiques
from app.schemas.statistiques import (
    StatistiquesGlobales,
    ProductionParAnnee,
    ProductionParRegion,
    ProductionParProduit,
    ProductionParFiliere,
    EvolutionTemporelle,
    ComparaisonAnnuelle,
    ClassementItem,
    ClassementResponse,
    DensiteProduction,
    RepartitionGeographique,
    TableauBordFiliere,
    TableauBordRegion,
)


# Liste de tous les exports
__all__ = [
    # Common
    "PaginationParams",
    "PaginationMeta",
    "PaginatedResponse",
    "FiltreTemporel",
    "FiltreGeographique",
    "FiltreProduction",
    "TriParams",
    "OrdreTriEnum",
    "FormatExportEnum",
    "MessageResponse",
    "ErrorResponse",
    "DeleteResponse",
    "HealthCheck",
    "APIInfo",
    # GeoJSON
    "PointGeometry",
    "MultiPointGeometry",
    "LineStringGeometry",
    "MultiLineStringGeometry",
    "PolygonGeometry",
    "MultiPolygonGeometry",
    "Feature",
    "FeatureCollection",
    "BoundingBox",
    "PointQuery",
    # Region
    "RegionBase",
    "RegionCreate",
    "RegionUpdate",
    "RegionResponse",
    "RegionListResponse",
    "RegionWithGeom",
    # Filiere
    "FiliereBase",
    "FiliereCreate",
    "FiliereUpdate",
    "FiliereResponse",
    "FiliereListResponse",
    # SourceDonnees
    "SourceDonneesBase",
    "SourceDonneesCreate",
    "SourceDonneesUpdate",
    "SourceDonneesResponse",
    "SourceDonneesListResponse",
    # ZoneHalieutique
    "ZoneHalieutiqueBase",
    "ZoneHalieutiqueCreate",
    "ZoneHalieutiqueUpdate",
    "ZoneHalieutiqueResponse",
    "ZoneHalieutiqueListResponse",
    "ZoneHalieutiqueWithGeom",
    # Departement
    "DepartementBase",
    "DepartementCreate",
    "DepartementUpdate",
    "DepartementResponse",
    "DepartementListResponse",
    "DepartementWithRegion",
    "DepartementWithGeom",
    # CategorieProduit
    "CategorieProduitBase",
    "CategorieProduitCreate",
    "CategorieProduitUpdate",
    "CategorieProduitResponse",
    "CategorieProduitListResponse",
    "CategorieProduitWithFiliere",
    # Commune
    "CommuneBase",
    "CommuneCreate",
    "CommuneUpdate",
    "CommuneResponse",
    "CommuneListResponse",
    "CommuneWithDepartement",
    "CommuneWithGeom",
    # Produit
    "ProduitBase",
    "ProduitCreate",
    "ProduitUpdate",
    "ProduitResponse",
    "ProduitListResponse",
    "ProduitWithCategorie",
    # BassinProduction
    "BassinProductionBase",
    "BassinProductionCreate",
    "BassinProductionUpdate",
    "BassinProductionResponse",
    "BassinProductionListResponse",
    "BassinProductionWithFiliere",
    "BassinProductionWithGeom",
    # Infrastructure
    "InfrastructureBase",
    "InfrastructureCreate",
    "InfrastructureUpdate",
    "InfrastructureResponse",
    "InfrastructureListResponse",
    "InfrastructureWithCommune",
    "InfrastructureWithGeom",
    # Production
    "ProductionBase",
    "ProductionCreate",
    "ProductionUpdate",
    "ProductionResponse",
    "ProductionListResponse",
    "ProductionWithRelations",
    # BassinCommune
    "BassinCommuneBase",
    "BassinCommuneCreate",
    "BassinCommuneUpdate",
    "BassinCommuneResponse",
    "BassinCommuneListResponse",
    "BassinCommuneWithRelations",
    # Statistiques
    "StatistiquesGlobales",
    "ProductionParAnnee",
    "ProductionParRegion",
    "ProductionParProduit",
    "ProductionParFiliere",
    "EvolutionTemporelle",
    "ComparaisonAnnuelle",
    "ClassementItem",
    "ClassementResponse",
    "DensiteProduction",
    "RepartitionGeographique",
    "TableauBordFiliere",
    "TableauBordRegion",
]