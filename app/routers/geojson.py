"""
GeoJSON Router
==============
Endpoints pour les données GeoJSON.
"""

from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services. geojson import geojson_service

router = APIRouter()


@router.get(
    "/regions",
    summary="GeoJSON des régions",
    description="Récupère toutes les régions au format GeoJSON FeatureCollection."
)
def get_regions_geojson(
    db: Session = Depends(get_db)
):
    """
    Récupère toutes les régions au format GeoJSON FeatureCollection.
    
    Chaque feature contient: 
    - Géométrie (polygone)
    - Propriétés:  id, nom, code_region, chef_lieu, population, superficie_km2
    """
    return geojson_service.get_regions_geojson(db)


@router.get(
    "/departements",
    summary="GeoJSON des départements",
    description="Récupère les départements au format GeoJSON FeatureCollection."
)
def get_departements_geojson(
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    db: Session = Depends(get_db)
):
    """
    Récupère les départements au format GeoJSON FeatureCollection.
    
    - **region_id**: Filtrer par région (optionnel)
    
    Chaque feature contient: 
    - Géométrie (polygone)
    - Propriétés: id, nom, code_departement, region_id, chef_lieu
    """
    return geojson_service.get_departements_geojson(db, region_id=region_id)


@router.get(
    "/communes",
    summary="GeoJSON des communes",
    description="Récupère les communes au format GeoJSON FeatureCollection."
)
def get_communes_geojson(
    departement_id: Optional[int] = Query(default=None, description="Filtrer par département"),
    db: Session = Depends(get_db)
):
    """
    Récupère les communes au format GeoJSON FeatureCollection.
    
    - **departement_id**: Filtrer par département (optionnel, recommandé pour performance)
    
    Chaque feature contient:
    - Géométrie (polygone)
    - Propriétés: id, nom, code_commune, departement_id, type_commune, population
    """
    return geojson_service.get_communes_geojson(db, departement_id=departement_id)


@router.get(
    "/zones-halieutiques",
    summary="GeoJSON des zones halieutiques",
    description="Récupère les zones halieutiques au format GeoJSON FeatureCollection."
)
def get_zones_halieutiques_geojson(
    type_zone: Optional[str] = Query(default=None, description="Filtrer par type (maritime, fluviale, lacustre)"),
    db: Session = Depends(get_db)
):
    """
    Récupère les zones halieutiques au format GeoJSON FeatureCollection.
    
    - **type_zone**: Filtrer par type de zone (optionnel)
    
    Chaque feature contient:
    - Géométrie (polygone ou multipolygone)
    - Propriétés: id, nom, type_zone, description
    """
    return geojson_service.get_zones_halieutiques_geojson(db, type_zone=type_zone)


@router.get(
    "/bassins",
    summary="GeoJSON des bassins de production",
    description="Récupère les bassins de production au format GeoJSON FeatureCollection."
)
def get_bassins_geojson(
    filiere_id: Optional[int] = Query(default=None, description="Filtrer par filière"),
    db: Session = Depends(get_db)
):
    """
    Récupère les bassins de production au format GeoJSON FeatureCollection. 
    
    - **filiere_id**: Filtrer par filière (optionnel)
    
    Chaque feature contient: 
    - Géométrie (polygone)
    - Propriétés: id, nom, code, filiere_id, description, importance
    """
    return geojson_service.get_bassins_geojson(db, filiere_id=filiere_id)


@router.get(
    "/infrastructures",
    summary="GeoJSON des infrastructures",
    description="Récupère les infrastructures au format GeoJSON FeatureCollection."
)
def get_infrastructures_geojson(
    type_infrastructure: Optional[str] = Query(default=None, description="Filtrer par type"),
    commune_id: Optional[int] = Query(default=None, description="Filtrer par commune"),
    db: Session = Depends(get_db)
):
    """
    Récupère les infrastructures au format GeoJSON FeatureCollection.
    
    - **type_infrastructure**: Filtrer par type (optionnel)
    - **commune_id**: Filtrer par commune (optionnel)
    
    Chaque feature contient:
    - Géométrie (point)
    - Propriétés:  id, nom, type_infrastructure, commune_id, capacite, adresse, contact
    """
    return geojson_service.get_infrastructures_geojson(
        db,
        type_infrastructure=type_infrastructure,
        commune_id=commune_id
    )