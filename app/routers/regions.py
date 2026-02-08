"""
Regions Router
==============
Endpoints pour les régions.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.region import region_service
from app.schemas.region import (
    RegionResponse,
    RegionListResponse
)
from app.schemas.departement import DepartementResponse

router = APIRouter()


@router.get(
    "/",
    response_model=RegionListResponse,
    summary="Liste des régions",
    description="Récupère la liste de toutes les régions du Cameroun."
)
def get_regions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des régions.
    
    - **skip**: Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    """
    regions = region_service.get_multi(db, skip=skip, limit=limit)
    total = region_service.count(db)
    
    return {
        "total": total,
        "items": regions
    }


@router.get(
    "/search",
    response_model=List[RegionResponse],
    summary="Recherche de régions",
    description="Recherche des régions par nom."
)
def search_regions(
    q: str = Query(..., min_length=2, description="Terme de recherche"),
    limit: int = Query(default=10, le=50, description="Nombre maximum de résultats"),
    db: Session = Depends(get_db)
):
    """
    Recherche des régions par nom.
    
    - **q**: Terme de recherche (minimum 2 caractères)
    - **limit**: Nombre maximum de résultats
    """
    return region_service.search(db, q, limit)


@router.get(
    "/{region_id}",
    response_model=RegionResponse,
    summary="Détail d'une région",
    description="Récupère les informations détaillées d'une région."
)
def get_region(
    region_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère une région par son ID.
    
    - **region_id**: ID de la région
    """
    region = region_service.get(db, region_id)
    if not region:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Région avec l'ID {region_id} non trouvée"
        )
    return region


@router.get(
    "/{region_id}/departements",
    summary="Départements d'une région",
    description="Récupère tous les départements d'une région."
)
def get_region_departements(
    region_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère les départements d'une région.
    
    - **region_id**: ID de la région
    """
    region = region_service.get(db, region_id)
    if not region:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Région avec l'ID {region_id} non trouvée"
        )
    
    departements = region_service.get_departements(db, region_id)
    
    # Sérialiser via le schéma Pydantic pour exclure geom
    departements_data = [
        DepartementResponse.model_validate(dept).model_dump()
        for dept in departements
    ]
    
    return {
        "region_id": region_id,
        "region_nom": region.nom,
        "total": len(departements_data),
        "departements": departements_data
    }


@router.get(
    "/{region_id}/productions",
    summary="Productions d'une région",
    description="Récupère les statistiques de production d'une région."
)
def get_region_productions(
    region_id: int,
    annee: Optional[int] = Query(default=None, description="Filtrer par année"),
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    limit: int = Query(default=100, le=500, description="Nombre maximum de résultats"),
    db: Session = Depends(get_db)
):
    """
    Récupère les productions d'une région.
    
    - **region_id**: ID de la région
    - **annee**: Année spécifique (optionnel)
    - **produit_id**: Produit spécifique (optionnel)
    - **limit**: Nombre maximum de résultats
    """
    region = region_service.get(db, region_id)
    if not region:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Région avec l'ID {region_id} non trouvée"
        )
    
    productions = region_service.get_productions(
        db, region_id, annee=annee, produit_id=produit_id, limit=limit
    )
    stats = region_service.get_productions_stats(db, region_id, annee=annee)
    
    return {
        "region_id": region_id,
        "region_nom": region.nom,
        "annee": annee,
        "statistiques": stats,
        "total": len(productions),
        "productions": productions
    }