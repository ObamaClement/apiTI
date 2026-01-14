"""
Zones Halieutiques Router
=========================
Endpoints pour les zones halieutiques. 
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core. database import get_db
from app.services.zone_halieutique import zone_halieutique_service
from app.schemas. zone_halieutique import (
    ZoneHalieutiqueResponse,
    ZoneHalieutiqueListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=ZoneHalieutiqueListResponse,
    summary="Liste des zones halieutiques",
    description="Récupère la liste de toutes les zones halieutiques."
)
def get_zones_halieutiques(
    skip: int = 0,
    limit: int = 100,
    type_zone: Optional[str] = Query(default=None, description="Filtrer par type (maritime, fluviale, lacustre)"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des zones halieutiques.
    
    - **skip**: Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    - **type_zone**: Filtrer par type de zone (optionnel)
    """
    if type_zone: 
        zones = zone_halieutique_service.get_by_type(db, type_zone)
        total = len(zones)
    else:
        zones = zone_halieutique_service.get_multi(db, skip=skip, limit=limit)
        total = zone_halieutique_service.count(db)
    
    return {
        "total": total,
        "items": zones
    }


@router.get(
    "/types",
    summary="Types de zones disponibles",
    description="Récupère la liste des types de zones halieutiques disponibles."
)
def get_types_zones(
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des types de zones disponibles.
    """
    types = zone_halieutique_service.get_types_disponibles(db)
    return {
        "total": len(types),
        "types": types
    }


@router.get(
    "/{zone_id}",
    response_model=ZoneHalieutiqueResponse,
    summary="Détail d'une zone halieutique",
    description="Récupère les informations détaillées d'une zone halieutique."
)
def get_zone_halieutique(
    zone_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère une zone halieutique par son ID.
    
    - **zone_id**: ID de la zone
    """
    zone = zone_halieutique_service.get(db, zone_id)
    if not zone:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Zone halieutique avec l'ID {zone_id} non trouvée"
        )
    return zone


@router.get(
    "/{zone_id}/geojson",
    summary="GeoJSON d'une zone halieutique",
    description="Récupère une zone halieutique au format GeoJSON."
)
def get_zone_geojson(
    zone_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère une zone halieutique au format GeoJSON Feature. 
    
    - **zone_id**: ID de la zone
    """
    geojson = zone_halieutique_service.get_geojson(db, zone_id)
    if not geojson: 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Zone halieutique avec l'ID {zone_id} non trouvée"
        )
    return geojson