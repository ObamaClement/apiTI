"""
Bassins Router
==============
Endpoints pour les bassins de production.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy. orm import Session

from app.core.database import get_db
from app.services.bassin_production import bassin_production_service
from app.schemas. bassin_production import (
    BassinProductionResponse,
    BassinProductionListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=BassinProductionListResponse,
    summary="Liste des bassins de production",
    description="Récupère la liste de tous les bassins de production."
)
def get_bassins(
    skip: int = 0,
    limit: int = 100,
    filiere_id: Optional[int] = Query(default=None, description="Filtrer par filière"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des bassins de production.
    
    - **skip**: Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    - **filiere_id**:  Filtrer par filière (optionnel)
    """
    if filiere_id:
        bassins = bassin_production_service.get_by_filiere(db, filiere_id)
        total = len(bassins)
    else:
        bassins = bassin_production_service.get_multi(db, skip=skip, limit=limit)
        total = bassin_production_service. count(db)
    
    return {
        "total": total,
        "items": bassins
    }


@router.get(
    "/search",
    response_model=List[BassinProductionResponse],
    summary="Recherche de bassins",
    description="Recherche des bassins par nom."
)
def search_bassins(
    q: str = Query(..., min_length=2, description="Terme de recherche"),
    limit: int = Query(default=10, le=50, description="Nombre maximum de résultats"),
    db: Session = Depends(get_db)
):
    """
    Recherche des bassins par nom.
    
    - **q**: Terme de recherche (minimum 2 caractères)
    - **limit**: Nombre maximum de résultats
    """
    return bassin_production_service.search(db, q, limit)


@router.get(
    "/{bassin_id}",
    response_model=BassinProductionResponse,
    summary="Détail d'un bassin",
    description="Récupère les informations détaillées d'un bassin de production."
)
def get_bassin(
    bassin_id: int,
    db:  Session = Depends(get_db)
):
    """
    Récupère un bassin par son ID.
    
    - **bassin_id**: ID du bassin
    """
    bassin = bassin_production_service.get(db, bassin_id)
    if not bassin:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Bassin avec l'ID {bassin_id} non trouvé"
        )
    return bassin


@router.get(
    "/{bassin_id}/geojson",
    summary="GeoJSON d'un bassin",
    description="Récupère un bassin au format GeoJSON."
)
def get_bassin_geojson(
    bassin_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère un bassin au format GeoJSON Feature. 
    
    - **bassin_id**: ID du bassin
    """
    geojson = bassin_production_service.get_geojson(db, bassin_id)
    if not geojson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Bassin avec l'ID {bassin_id} non trouvé"
        )
    return geojson


@router. get(
    "/filiere/{filiere_id}/geojson",
    summary="GeoJSON des bassins d'une filière",
    description="Récupère tous les bassins d'une filière au format GeoJSON."
)
def get_bassins_filiere_geojson(
    filiere_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère tous les bassins d'une filière au format GeoJSON FeatureCollection.
    
    - **filiere_id**: ID de la filière
    """
    return bassin_production_service.get_by_filiere_geojson(db, filiere_id)