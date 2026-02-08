"""
Communes Router
===============
Endpoints pour les communes.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.commune import commune_service
from app.schemas.commune import (
    CommuneResponse,
    CommuneListResponse
)
from app.schemas.infrastructure import InfrastructureResponse

router = APIRouter()


@router.get(
    "/",
    response_model=CommuneListResponse,
    summary="Liste des communes",
    description="Récupère la liste de toutes les communes."
)
def get_communes(
    skip: int = 0,
    limit: int = 100,
    departement_id: Optional[int] = Query(default=None, description="Filtrer par département"),
    type_commune: Optional[str] = Query(default=None, description="Filtrer par type (urbaine, rurale)"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des communes.
    
    - **skip**: Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    - **departement_id**: Filtrer par département (optionnel)
    - **type_commune**: Filtrer par type (optionnel)
    """
    if departement_id:
        communes = commune_service.get_by_departement(db, departement_id)
        total = len(communes)
    elif type_commune:
        communes = commune_service.get_by_type(db, type_commune)
        total = len(communes)
    else:
        communes = commune_service.get_multi(db, skip=skip, limit=limit)
        total = commune_service.count(db)
    
    return {
        "total": total,
        "items": communes
    }


@router.get(
    "/search",
    response_model=List[CommuneResponse],
    summary="Recherche de communes",
    description="Recherche des communes par nom."
)
def search_communes(
    q: str = Query(..., min_length=2, description="Terme de recherche"),
    limit: int = Query(default=10, le=50, description="Nombre maximum de résultats"),
    departement_id: Optional[int] = Query(default=None, description="Filtrer par département"),
    db: Session = Depends(get_db)
):
    """
    Recherche des communes par nom.
    
    - **q**: Terme de recherche (minimum 2 caractères)
    - **limit**: Nombre maximum de résultats
    - **departement_id**: Filtrer par département (optionnel)
    """
    return commune_service.search(db, q, limit, departement_id)


@router.get(
    "/{commune_id}",
    response_model=CommuneResponse,
    summary="Détail d'une commune",
    description="Récupère les informations détaillées d'une commune."
)
def get_commune(
    commune_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère une commune par son ID.
    
    - **commune_id**: ID de la commune
    """
    commune = commune_service.get(db, commune_id)
    if not commune:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Commune avec l'ID {commune_id} non trouvée"
        )
    return commune


@router.get(
    "/{commune_id}/infrastructures",
    summary="Infrastructures d'une commune",
    description="Récupère toutes les infrastructures d'une commune."
)
def get_commune_infrastructures(
    commune_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère les infrastructures d'une commune.
    
    - **commune_id**: ID de la commune
    """
    commune = commune_service.get(db, commune_id)
    if not commune:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Commune avec l'ID {commune_id} non trouvée"
        )
    
    infrastructures = commune_service.get_infrastructures(db, commune_id)
    
    # Sérialiser via le schéma Pydantic pour exclure geom
    infrastructures_data = [
        InfrastructureResponse.model_validate(infra).model_dump()
        for infra in infrastructures
    ]
    
    return {
        "commune_id": commune_id,
        "commune_nom": commune.nom,
        "total": len(infrastructures_data),
        "infrastructures": infrastructures_data
    }


@router.get(
    "/{commune_id}/productions",
    summary="Productions d'une commune",
    description="Récupère les statistiques de production d'une commune."
)
def get_commune_productions(
    commune_id: int,
    annee: Optional[int] = Query(default=None, description="Filtrer par année"),
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    limit: int = Query(default=100, le=500, description="Nombre maximum de résultats"),
    db: Session = Depends(get_db)
):
    """
    Récupère les productions d'une commune.
    
    - **commune_id**: ID de la commune
    - **annee**: Année spécifique (optionnel)
    - **produit_id**: Produit spécifique (optionnel)
    - **limit**: Nombre maximum de résultats
    """
    commune = commune_service.get(db, commune_id)
    if not commune:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Commune avec l'ID {commune_id} non trouvée"
        )
    
    productions = commune_service.get_productions(
        db, commune_id, annee=annee, produit_id=produit_id, limit=limit
    )
    
    return {
        "commune_id": commune_id,
        "commune_nom": commune.nom,
        "annee": annee,
        "total": len(productions),
        "productions": productions
    }


@router.get(
    "/{commune_id}/resume",
    summary="Résumé d'une commune",
    description="Récupère un résumé complet d'une commune."
)
def get_commune_resume(
    commune_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère un résumé complet d'une commune.
    
    - **commune_id**: ID de la commune
    """
    resume = commune_service.get_resume(db, commune_id)
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Commune avec l'ID {commune_id} non trouvée"
        )
    return resume