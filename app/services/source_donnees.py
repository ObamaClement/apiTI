"""
Source Donnees Service
======================
Logique métier pour les sources de données.
"""

from typing import List, Optional
from sqlalchemy.orm import Session

from app.repositories.source_donnees import source_donnees_repository
from app.models.source_donnees import SourceDonnees
from app. schemas.source_donnees import SourceDonneesCreate, SourceDonneesUpdate


class SourceDonneesService:
    """Service pour la gestion des sources de données."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[SourceDonnees]:
        """Récupère une source par son ID."""
        return source_donnees_repository.get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[SourceDonnees]:
        """Récupère une source par son code."""
        return source_donnees_repository. get_by_code(db, code)
    
    def get_all(self, db: Session) -> List[SourceDonnees]:
        """Récupère toutes les sources."""
        return source_donnees_repository.get_all_ordered(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit:  int = 100
    ) -> List[SourceDonnees]: 
        """Récupère une liste paginée de sources."""
        return source_donnees_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de sources."""
        return source_donnees_repository.count(db)
    
    def create(self, db: Session, *, obj_in: SourceDonneesCreate) -> SourceDonnees:
        """Crée une nouvelle source."""
        return source_donnees_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: SourceDonneesUpdate
    ) -> Optional[SourceDonnees]:
        """Met à jour une source."""
        db_obj = source_donnees_repository.get(db, id)
        if db_obj:
            return source_donnees_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[SourceDonnees]: 
        """Supprime une source."""
        return source_donnees_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de filtrage
    # ==========================================
    
    def get_by_fiabilite(self, db: Session, fiabilite: str) -> List[SourceDonnees]:
        """Récupère les sources par niveau de fiabilité."""
        return source_donnees_repository.get_by_fiabilite(db, fiabilite)


# Instance singleton
source_donnees_service = SourceDonneesService()