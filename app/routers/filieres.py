"""
Filieres Router
===============
Endpoints pour les filières. 
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core. database import get_db
from app.services.filiere import filiere_service
from app.schemas. filiere import (
    FiliereResponse,
    FiliereListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=FiliereListResponse,
    summary="Liste des filières",
    description="Récupère la liste de toutes les filières agricoles."
)
def get_filieres(
    skip: int = 0,
    limit: int = 100,
    db:  Session = Depends(get_db)
):
    """
    Récupère la liste des filières. 
    
    - **skip**:  Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    """
    filieres = filiere_service.get_multi(db, skip=skip, limit=limit)
    total = filiere_service.count(db)
    
    return {
        "total": total,
        "items": filieres
    }


@router.get(
    "/search",
    response_model=List[FiliereResponse],
    summary="Recherche de filières",
    description="Recherche des filières par nom."
)
def search_filieres(
    q: str = Query(..., min_length=2, description="Terme de recherche"),
    limit: int = Query(default=10, le=50, description="Nombre maximum de résultats"),
    db: Session = Depends(get_db)
):
    """
    Recherche des filières par nom.
    
    - **q**: Terme de recherche (minimum 2 caractères)
    - **limit**: Nombre maximum de résultats
    """
    return filiere_service.search(db, q, limit)


@router.get(
    "/{filiere_id}",
    response_model=FiliereResponse,
    summary="Détail d'une filière",
    description="Récupère les informations détaillées d'une filière."
)
def get_filiere(
    filiere_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère une filière par son ID.
    
    - **filiere_id**: ID de la filière
    """
    filiere = filiere_service.get(db, filiere_id)
    if not filiere: 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Filière avec l'ID {filiere_id} non trouvée"
        )
    return filiere


@router.get(
    "/{filiere_id}/categories",
    summary="Catégories d'une filière",
    description="Récupère toutes les catégories de produits d'une filière."
)
def get_filiere_categories(
    filiere_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère les catégories d'une filière.
    
    - **filiere_id**:  ID de la filière
    """
    filiere = filiere_service.get(db, filiere_id)
    if not filiere:
        raise HTTPException(
            status_code=status. HTTP_404_NOT_FOUND,
            detail=f"Filière avec l'ID {filiere_id} non trouvée"
        )
    
    categories = filiere_service.get_categories(db, filiere_id)
    return {
        "filiere_id": filiere_id,
        "filiere_nom": filiere.nom,
        "total":  len(categories),
        "categories": categories
    }


@router.get(
    "/{filiere_id}/produits",
    summary="Produits d'une filière",
    description="Récupère tous les produits d'une filière."
)
def get_filiere_produits(
    filiere_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère les produits d'une filière. 
    
    - **filiere_id**: ID de la filière
    """
    filiere = filiere_service.get(db, filiere_id)
    if not filiere:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Filière avec l'ID {filiere_id} non trouvée"
        )
    
    produits = filiere_service.get_produits(db, filiere_id)
    return {
        "filiere_id": filiere_id,
        "filiere_nom": filiere.nom,
        "total": len(produits),
        "produits": produits
    }