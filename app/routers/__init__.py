"""
Routers Module
==============
Définition des endpoints API REST.
"""

from fastapi import APIRouter

# Import des routers
from app.routers.sources import router as sources_router
from app.routers.filieres import router as filieres_router
from app.routers.categories import router as categories_router
from app.routers.regions import router as regions_router
from app.routers.departements import router as departements_router
from app.routers.communes import router as communes_router
from app.routers.produits import router as produits_router
from app.routers.productions import router as productions_router
from app.routers.bassins import router as bassins_router
from app.routers.zones_halieutiques import router as zones_halieutiques_router
from app.routers.infrastructures import router as infrastructures_router
from app.routers.statistiques import router as statistiques_router
from app.routers.geojson import router as geojson_router


# Router principal qui regroupe tous les routers
api_router = APIRouter()

# Inclusion des routers avec leurs préfixes et tags
api_router.include_router(
    sources_router,
    prefix="/sources",
    tags=["Sources de données"]
)

api_router.include_router(
    filieres_router,
    prefix="/filieres",
    tags=["Filières"]
)

api_router.include_router(
    categories_router,
    prefix="/categories",
    tags=["Catégories de produits"]
)

api_router.include_router(
    regions_router,
    prefix="/regions",
    tags=["Régions"]
)

api_router.include_router(
    departements_router,
    prefix="/departements",
    tags=["Départements"]
)

api_router.include_router(
    communes_router,
    prefix="/communes",
    tags=["Communes"]
)

api_router.include_router(
    produits_router,
    prefix="/produits",
    tags=["Produits"]
)

api_router.include_router(
    productions_router,
    prefix="/productions",
    tags=["Productions"]
)

api_router.include_router(
    bassins_router,
    prefix="/bassins",
    tags=["Bassins de production"]
)

api_router.include_router(
    zones_halieutiques_router,
    prefix="/zones-halieutiques",
    tags=["Zones halieutiques"]
)

api_router.include_router(
    infrastructures_router,
    prefix="/infrastructures",
    tags=["Infrastructures"]
)

api_router.include_router(
    statistiques_router,
    prefix="/statistiques",
    tags=["Statistiques"]
)

api_router.include_router(
    geojson_router,
    prefix="/geojson",
    tags=["GeoJSON"]
)


__all__ = ["api_router"]