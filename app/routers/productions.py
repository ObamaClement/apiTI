"""
Productions Router
==================
Endpoints pour les productions. 
Router le plus complexe avec filtres multiples et agrégations.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.production import production_service
from app.schemas.production import (
    ProductionResponse,
    ProductionListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=ProductionListResponse,
    summary="Liste des productions",
    description="Récupère la liste des productions avec filtres multiples."
)
def get_productions(
    skip: int = Query(default=0, ge=0, description="Nombre d'éléments à sauter"),
    limit: int = Query(default=100, ge=1, le=500, description="Nombre maximum d'éléments"),
    annee: Optional[int] = Query(default=None, description="Filtrer par année"),
    annee_debut: Optional[int] = Query(default=None, description="Année de début (plage)"),
    annee_fin: Optional[int] = Query(default=None, description="Année de fin (plage)"),
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    categorie_id: Optional[int] = Query(default=None, description="Filtrer par catégorie"),
    filiere_id: Optional[int] = Query(default=None, description="Filtrer par filière"),
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    departement_id: Optional[int] = Query(default=None, description="Filtrer par département"),
    commune_id: Optional[int] = Query(default=None, description="Filtrer par commune"),
    saison: Optional[str] = Query(default=None, description="Filtrer par saison"),
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des productions avec filtres multiples.
    
    Filtres disponibles: 
    - **annee**: Année spécifique
    - **annee_debut/annee_fin**: Plage d'années
    - **produit_id**: Produit spécifique
    - **categorie_id**: Catégorie de produit
    - **filiere_id**: Filière
    - **region_id**:  Région
    - **departement_id**: Département
    - **commune_id**: Commune
    - **saison**: Saison de production
    """
    productions = production_service.get_filtered(
        db,
        skip=skip,
        limit=limit,
        annee=annee,
        annee_debut=annee_debut,
        annee_fin=annee_fin,
        produit_id=produit_id,
        categorie_id=categorie_id,
        filiere_id=filiere_id,
        region_id=region_id,
        departement_id=departement_id,
        commune_id=commune_id,
        saison=saison
    )
    
    total = production_service.count_filtered(
        db,
        annee=annee,
        annee_debut=annee_debut,
        annee_fin=annee_fin,
        produit_id=produit_id,
        region_id=region_id,
        departement_id=departement_id,
        commune_id=commune_id
    )
    
    return {
        "total": total,
        "items": productions
    }


@router.get(
    "/annees",
    summary="Années disponibles",
    description="Récupère la liste des années disponibles dans les données."
)
def get_annees_disponibles(
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des années disponibles. 
    """
    annees = production_service.get_annees_disponibles(db)
    return {
        "total": len(annees),
        "annees": annees
    }


@router.get(
    "/saisons",
    summary="Saisons disponibles",
    description="Récupère la liste des saisons disponibles dans les données."
)
def get_saisons_disponibles(
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des saisons disponibles.
    """
    saisons = production_service.get_saisons_disponibles(db)
    return {
        "total": len(saisons),
        "saisons": saisons
    }


@router.get(
    "/resume",
    summary="Résumé global des productions",
    description="Récupère un résumé global des productions."
)
def get_resume_global(
    annee: Optional[int] = Query(default=None, description="Année spécifique"),
    db: Session = Depends(get_db)
):
    """
    Récupère un résumé global des productions.
    
    - **annee**: Année spécifique (optionnel)
    """
    return production_service.get_resume_global(db, annee=annee)


@router.get(
    "/par-annee",
    summary="Productions agrégées par année",
    description="Récupère les productions agrégées par année."
)
def get_productions_par_annee(
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    annee_debut: Optional[int] = Query(default=None, description="Année de début"),
    annee_fin: Optional[int] = Query(default=None, description="Année de fin"),
    db: Session = Depends(get_db)
):
    """
    Récupère les productions agrégées par année.
    
    - **produit_id**:  Produit spécifique (optionnel)
    - **region_id**: Région spécifique (optionnel)
    - **annee_debut**: Année de début (optionnel)
    - **annee_fin**: Année de fin (optionnel)
    """
    aggregations = production_service.get_aggregation_par_annee(
        db,
        produit_id=produit_id,
        region_id=region_id,
        annee_debut=annee_debut,
        annee_fin=annee_fin
    )
    return {
        "produit_id": produit_id,
        "region_id":  region_id,
        "total": len(aggregations),
        "donnees": aggregations
    }


@router.get(
    "/par-region",
    summary="Productions agrégées par région",
    description="Récupère les productions agrégées par région."
)
def get_productions_par_region(
    annee:  Optional[int] = Query(default=None, description="Filtrer par année"),
    produit_id: Optional[int] = Query(default=None, description="Filtrer par produit"),
    db: Session = Depends(get_db)
):
    """
    Récupère les productions agrégées par région.
    
    - **annee**: Année spécifique (optionnel)
    - **produit_id**: Produit spécifique (optionnel)
    """
    aggregations = production_service.get_aggregation_par_region(
        db,
        annee=annee,
        produit_id=produit_id
    )
    return {
        "annee": annee,
        "produit_id": produit_id,
        "total": len(aggregations),
        "donnees": aggregations
    }


@router. get(
    "/par-produit",
    summary="Productions agrégées par produit",
    description="Récupère les productions agrégées par produit."
)
def get_productions_par_produit(
    annee: Optional[int] = Query(default=None, description="Filtrer par année"),
    region_id: Optional[int] = Query(default=None, description="Filtrer par région"),
    db: Session = Depends(get_db)
):
    """
    Récupère les productions agrégées par produit.
    
    - **annee**:  Année spécifique (optionnel)
    - **region_id**: Région spécifique (optionnel)
    """
    aggregations = production_service.get_aggregation_par_produit(
        db,
        annee=annee,
        region_id=region_id
    )
    return {
        "annee": annee,
        "region_id": region_id,
        "total":  len(aggregations),
        "donnees": aggregations
    }


@router.get(
    "/{production_id}",
    response_model=ProductionResponse,
    summary="Détail d'une production",
    description="Récupère les informations détaillées d'une production."
)
def get_production(
    production_id:  int,
    db: Session = Depends(get_db)
):
    """
    Récupère une production par son ID. 
    
    - **production_id**: ID de la production
    """
    production = production_service.get(db, production_id)
    if not production: 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Production avec l'ID {production_id} non trouvée"
        )
    return production