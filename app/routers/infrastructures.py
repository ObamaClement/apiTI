"""
Infrastructures Router
======================
Endpoints pour les infrastructures. 
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core. database import get_db
from app.services.infrastructure import infrastructure_service
from app.schemas.infrastructure import (
    InfrastructureResponse,
    InfrastructureListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=InfrastructureListResponse,
    summary="Liste des infrastructures",
    description="Récupère la liste de toutes les infrastructures."
)
def get_infrastructures(
    skip: int = 0,
    limit: int = 100,
    type_infrastructure: Optional[str] = Query(default=None, description="Filtrer par type"),
    commune_id: Optional[int] = Query(default=None, description="Filtrer par commune"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des infrastructures.
    
    - **skip**: Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    - **type_infrastructure**: Filtrer par type (optionnel)
    - **commune_id**: Filtrer par commune (optionnel)
    """
    if type_infrastructure: 
        infrastructures = infrastructure_service.get_by_type(db, type_infrastructure)
        total = len(infrastructures)
    elif commune_id:
        infrastructures = infrastructure_service.get_by_commune(db, commune_id)
        total = len(infrastructures)
    else:
        infrastructures = infrastructure_service.get_multi(db, skip=skip, limit=limit)
        total = infrastructure_service.count(db)
    
    return {
        "total": total,
        "items": infrastructures
    }


@router.get(
    "/types",
    summary="Types d'infrastructures disponibles",
    description="Récupère la liste des types d'infrastructures disponibles."
)
def get_types_infrastructures(
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des types d'infrastructures disponibles. 
    """
    types = infrastructure_service.get_types_disponibles(db)
    return {
        "total": len(types),
        "types": types
    }


@router.get(
    "/stats",
    summary="Statistiques des infrastructures",
    description="Récupère les statistiques des infrastructures par type."
)
def get_stats_infrastructures(
    db: Session = Depends(get_db)
):
    """
    Récupère les statistiques des infrastructures par type.
    """
    stats = infrastructure_service.get_stats_par_type(db)
    return {
        "total_types": len(stats),
        "statistiques": stats
    }


@router.get(
    "/{infrastructure_id}",
    response_model=InfrastructureResponse,
    summary="Détail d'une infrastructure",
    description="Récupère les informations détaillées d'une infrastructure."
)
def get_infrastructure(
    infrastructure_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère une infrastructure par son ID. 
    
    - **infrastructure_id**: ID de l'infrastructure
    """
    infrastructure = infrastructure_service.get(db, infrastructure_id)
    if not infrastructure: 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Infrastructure avec l'ID {infrastructure_id} non trouvée"
        )
    return infrastructure


@router.get(
    "/{infrastructure_id}/geojson",
    summary="GeoJSON d'une infrastructure",
    description="Récupère une infrastructure au format GeoJSON."
)
def get_infrastructure_geojson(
    infrastructure_id: int,
    db:  Session = Depends(get_db)
):
    """
    Récupère une infrastructure au format GeoJSON Feature.
    
    - **infrastructure_id**: ID de l'infrastructure
    """
    geojson = infrastructure_service.get_geojson(db, infrastructure_id)
    if not geojson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Infrastructure avec l'ID {infrastructure_id} non trouvée"
        )
    return geojson