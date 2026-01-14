"""
Statistiques Router
===================
Endpoints pour les statistiques et agrégations.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core. database import get_db
from app.services.statistiques import statistiques_service

router = APIRouter()


@router.get(
    "/globales",
    summary="Statistiques globales",
    description="Récupère les statistiques globales du système."
)
def get_statistiques_globales(
    db: Session = Depends(get_db)
):
    """
    Récupère les statistiques globales: 
    - Nombre de régions, départements, communes
    - Nombre de filières, catégories, produits
    - Nombre de productions, infrastructures
    - Population et superficie totales
    """
    return statistiques_service.get_statistiques_globales(db)


@router.get(
    "/production",
    summary="Statistiques de production",
    description="Récupère les statistiques globales de production."
)
def get_statistiques_production(
    annee: Optional[int] = Query(default=None, description="Année spécifique"),
    db: Session = Depends(get_db)
):
    """
    Récupère les statistiques globales de production. 
    
    - **annee**: Année spécifique (optionnel)
    """
    return statistiques_service.get_production_globale(db, annee=annee)


@router.get(
    "/evolution",
    summary="Évolution de la production",
    description="Récupère l'évolution de la production dans le temps."
)
def get_evolution_production(
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    annee_debut: Optional[int] = Query(default=None, description="Année de début"),
    annee_fin: Optional[int] = Query(default=None, description="Année de fin"),
    db: Session = Depends(get_db)
):
    """
    Récupère l'évolution de la production dans le temps. 
    
    - **produit_id**: Produit spécifique (optionnel)
    - **region_id**:  Région spécifique (optionnel)
    - **annee_debut**: Année de début (optionnel)
    - **annee_fin**: Année de fin (optionnel)
    """
    return statistiques_service.get_evolution_production(
        db,
        produit_id=produit_id,
        region_id=region_id,
        annee_debut=annee_debut,
        annee_fin=annee_fin
    )


@router.get(
    "/top-regions",
    summary="Top régions productrices",
    description="Récupère le classement des régions productrices."
)
def get_top_regions(
    annee: Optional[int] = Query(default=None, description="Année spécifique"),
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    limit: int = Query(default=10, ge=1, le=50, description="Nombre de résultats"),
    db: Session = Depends(get_db)
):
    """
    Récupère le classement des régions productrices.
    
    - **annee**: Année spécifique (optionnel)
    - **produit_id**: Produit spécifique (optionnel)
    - **limit**: Nombre de résultats (défaut: 10)
    """
    return statistiques_service. get_top_regions_productrices(
        db,
        annee=annee,
        produit_id=produit_id,
        limit=limit
    )


@router.get(
    "/top-produits",
    summary="Top produits",
    description="Récupère le classement des produits."
)
def get_top_produits(
    annee:  Optional[int] = Query(default=None, description="Année spécifique"),
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    limit: int = Query(default=10, ge=1, le=50, description="Nombre de résultats"),
    db: Session = Depends(get_db)
):
    """
    Récupère le classement des produits.
    
    - **annee**: Année spécifique (optionnel)
    - **region_id**: Région spécifique (optionnel)
    - **limit**: Nombre de résultats (défaut: 10)
    """
    return statistiques_service.get_top_produits(
        db,
        annee=annee,
        region_id=region_id,
        limit=limit
    )


@router.get(
    "/comparaison/annees",
    summary="Comparaison entre années",
    description="Compare les productions entre deux années."
)
def comparer_annees(
    annee_reference: int = Query(... , description="Année de référence"),
    annee_comparaison: int = Query(..., description="Année de comparaison"),
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    db: Session = Depends(get_db)
):
    """
    Compare les productions entre deux années.
    
    - **annee_reference**:  Première année (obligatoire)
    - **annee_comparaison**: Deuxième année (obligatoire)
    - **produit_id**: Produit spécifique (optionnel)
    - **region_id**:  Région spécifique (optionnel)
    """
    return statistiques_service.comparer_annees(
        db,
        annee_reference=annee_reference,
        annee_comparaison=annee_comparaison,
        produit_id=produit_id,
        region_id=region_id
    )