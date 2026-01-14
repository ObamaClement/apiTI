"""
Categories Router
=================
Endpoints pour les catégories de produits.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core. database import get_db
from app.services.categorie_produit import categorie_produit_service
from app.schemas. categorie_produit import (
    CategorieProduitResponse,
    CategorieProduitListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=CategorieProduitListResponse,
    summary="Liste des catégories",
    description="Récupère la liste de toutes les catégories de produits."
)
def get_categories(
    skip: int = 0,
    limit: int = 100,
    filiere_id: int = Query(default=None, description="Filtrer par filière"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des catégories de produits. 
    
    - **skip**:  Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    - **filiere_id**:  Filtrer par filière (optionnel)
    """
    if filiere_id:
        categories = categorie_produit_service.get_by_filiere(db, filiere_id)
        total = len(categories)
    else:
        categories = categorie_produit_service.get_multi(db, skip=skip, limit=limit)
        total = categorie_produit_service. count(db)
    
    return {
        "total": total,
        "items": categories
    }


@router.get(
    "/{categorie_id}",
    response_model=CategorieProduitResponse,
    summary="Détail d'une catégorie",
    description="Récupère les informations détaillées d'une catégorie."
)
def get_categorie(
    categorie_id:  int,
    db: Session = Depends(get_db)
):
    """
    Récupère une catégorie par son ID.
    
    - **categorie_id**: ID de la catégorie
    """
    categorie = categorie_produit_service.get(db, categorie_id)
    if not categorie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Catégorie avec l'ID {categorie_id} non trouvée"
        )
    return categorie


@router.get(
    "/{categorie_id}/produits",
    summary="Produits d'une catégorie",
    description="Récupère tous les produits d'une catégorie."
)
def get_categorie_produits(
    categorie_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère les produits d'une catégorie.
    
    - **categorie_id**:  ID de la catégorie
    """
    categorie = categorie_produit_service.get(db, categorie_id)
    if not categorie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Catégorie avec l'ID {categorie_id} non trouvée"
        )
    
    produits = categorie_produit_service. get_produits(db, categorie_id)
    return {
        "categorie_id":  categorie_id,
        "categorie_nom": categorie. nom,
        "total": len(produits),
        "produits": produits
    }