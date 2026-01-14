"""
Produits Router
===============
Endpoints pour les produits. 
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core. database import get_db
from app.services.produit import produit_service
from app.schemas. produit import (
    ProduitResponse,
    ProduitListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=ProduitListResponse,
    summary="Liste des produits",
    description="Récupère la liste de tous les produits agricoles."
)
def get_produits(
    skip: int = 0,
    limit:  int = 100,
    categorie_id: Optional[int] = Query(default=None, description="Filtrer par catégorie"),
    filiere_id: Optional[int] = Query(default=None, description="Filtrer par filière"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des produits. 
    
    - **skip**:  Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    - **categorie_id**:  Filtrer par catégorie (optionnel)
    - **filiere_id**: Filtrer par filière (optionnel)
    """
    if categorie_id:
        produits = produit_service.get_by_categorie(db, categorie_id)
        total = len(produits)
    elif filiere_id:
        produits = produit_service.get_by_filiere(db, filiere_id)
        total = len(produits)
    else:
        produits = produit_service.get_multi(db, skip=skip, limit=limit)
        total = produit_service. count(db)
    
    return {
        "total": total,
        "items": produits
    }


@router.get(
    "/search",
    response_model=List[ProduitResponse],
    summary="Recherche de produits",
    description="Recherche des produits par nom."
)
def search_produits(
    q: str = Query(..., min_length=2, description="Terme de recherche"),
    limit: int = Query(default=10, le=50, description="Nombre maximum de résultats"),
    categorie_id: Optional[int] = Query(default=None, description="Filtrer par catégorie"),
    filiere_id: Optional[int] = Query(default=None, description="Filtrer par filière"),
    db: Session = Depends(get_db)
):
    """
    Recherche des produits par nom.
    
    - **q**: Terme de recherche (minimum 2 caractères)
    - **limit**: Nombre maximum de résultats
    - **categorie_id**:  Filtrer par catégorie (optionnel)
    - **filiere_id**: Filtrer par filière (optionnel)
    """
    return produit_service.search(db, q, limit, categorie_id, filiere_id)


@router.get(
    "/{produit_id}",
    response_model=ProduitResponse,
    summary="Détail d'un produit",
    description="Récupère les informations détaillées d'un produit."
)
def get_produit(
    produit_id:  int,
    db: Session = Depends(get_db)
):
    """
    Récupère un produit par son ID.
    
    - **produit_id**: ID du produit
    """
    produit = produit_service.get(db, produit_id)
    if not produit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produit avec l'ID {produit_id} non trouvé"
        )
    return produit


@router. get(
    "/{produit_id}/resume",
    summary="Résumé d'un produit",
    description="Récupère un résumé complet d'un produit avec ses statistiques de production."
)
def get_produit_resume(
    produit_id: int,
    annee: Optional[int] = Query(default=None, description="Année spécifique"),
    db: Session = Depends(get_db)
):
    """
    Récupère un résumé complet d'un produit.
    
    - **produit_id**: ID du produit
    - **annee**:  Année spécifique (optionnel)
    """
    resume = produit_service.get_resume(db, produit_id, annee=annee)
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produit avec l'ID {produit_id} non trouvé"
        )
    return resume