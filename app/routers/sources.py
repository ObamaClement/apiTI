"""
Sources Router
==============
Endpoints pour les sources de données.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app. services.source_donnees import source_donnees_service
from app.schemas.source_donnees import (
    SourceDonneesResponse,
    SourceDonneesListResponse
)

router = APIRouter()


@router.get(
    "/",
    response_model=SourceDonneesListResponse,
    summary="Liste des sources de données",
    description="Récupère la liste de toutes les sources de données disponibles."
)
def get_sources(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Récupère la liste des sources de données.
    
    - **skip**:  Nombre d'éléments à sauter (pagination)
    - **limit**: Nombre maximum d'éléments à retourner
    """
    sources = source_donnees_service. get_multi(db, skip=skip, limit=limit)
    total = source_donnees_service. count(db)
    
    return {
        "total": total,
        "items": sources
    }


@router.get(
    "/{source_id}",
    response_model=SourceDonneesResponse,
    summary="Détail d'une source",
    description="Récupère les informations détaillées d'une source de données."
)
def get_source(
    source_id: int,
    db: Session = Depends(get_db)
):
    """
    Récupère une source de données par son ID. 
    
    - **source_id**: ID de la source de données
    """
    source = source_donnees_service.get(db, source_id)
    if not source:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Source de données avec l'ID {source_id} non trouvée"
        )
    return source