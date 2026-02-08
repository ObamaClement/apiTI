"""
Departements Router
===================
Endpoints pour les départements.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.departement import departement_service
from app.schemas.departement import (
    DepartementResponse,
    DepartementListResponse
)
from app.schemas.commune import CommuneResponse

router = APIRouter()


@router.get(
    "/",
    response_model=DepartementListResponse,
    summary="Liste des départements",
    description="Récupère la liste de tous les départements."
)
def get_departements(
    skip: int = 0,
    limit: int = 100,
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des départements.
    
    - **skip**: Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    - **region_id**: Filtrer par région (optionnel)
    """
    if region_id:
        departements = departement_service.get_by_region(db, region_id)
        total = len(departements)
    else:
        departements = departement_service.get_multi(db, skip=skip, limit=limit)
        total = departement_service.count(db)
    
    return {
        "total": total,
        "items": departements
    }


@router.get(
    "/search",
    response_model=List[DepartementResponse],
    summary="Recherche de départements",
    description="Recherche des départements par nom."
)
def search_departements(
    q: str = Query(..., min_length=2, description="Terme de recherche"),
    limit: int = Query(default=10, le=50, description="Nombre maximum de résultats"),
    db: Session = Depends(get_db)
):
    """
    Recherche des départements par nom.
    
    - **q**: Terme de recherche (minimum 2 caractères)
    - **limit**: Nombre maximum de résultats
    """
    return departement_service.search(db, q, limit)


@router.get(
    "/{departement_id}",
    response_model=DepartementResponse,
    summary="Détail d'un département",
    description="Récupère les informations détaillées d'un département."
)
def get_departement(
    departement_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère un département par son ID.
    
    - **departement_id**: ID du département
    """
    departement = departement_service.get(db, departement_id)
    if not departement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Département avec l'ID {departement_id} non trouvé"
        )
    return departement


@router.get(
    "/{departement_id}/communes",
    summary="Communes d'un département",
    description="Récupère toutes les communes d'un département."
)
def get_departement_communes(
    departement_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère les communes d'un département.
    
    - **departement_id**: ID du département
    """
    departement = departement_service.get(db, departement_id)
    if not departement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Département avec l'ID {departement_id} non trouvé"
        )
    
    communes = departement_service.get_communes(db, departement_id)
    
    # Sérialiser via le schéma Pydantic pour exclure geom/centroid
    communes_data = [
        CommuneResponse.model_validate(commune).model_dump()
        for commune in communes
    ]
    
    return {
        "departement_id": departement_id,
        "departement_nom": departement.nom,
        "total": len(communes_data),
        "communes": communes_data
    }


@router.get(
    "/{departement_id}/productions",
    summary="Productions d'un département",
    description="Récupère les statistiques de production d'un département."
)
def get_departement_productions(
    departement_id: int,
    annee: Optional[int] = Query(default=None, description="Filtrer par année"),
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    limit: int = Query(default=100, le=500, description="Nombre maximum de résultats"),
    db: Session = Depends(get_db)
):
    """
    Récupère les productions d'un département.
    
    - **departement_id**: ID du département
    - **annee**: Année spécifique (optionnel)
    - **produit_id**: Produit spécifique (optionnel)
    - **limit**: Nombre maximum de résultats
    """
    departement = departement_service.get(db, departement_id)
    if not departement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Département avec l'ID {departement_id} non trouvé"
        )
    
    productions = departement_service.get_productions(
        db, departement_id, annee=annee, produit_id=produit_id, limit=limit
    )
    stats = departement_service.get_productions_stats(db, departement_id, annee=annee)
    
    return {
        "departement_id": departement_id,
        "departement_nom": departement.nom,
        "annee": annee,
        "statistiques": stats,
        "total": len(productions),
        "productions": productions
    }