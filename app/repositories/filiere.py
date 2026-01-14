"""
Filiere Repository
==================
Opérations de base de données pour les filières.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.repositories.base import BaseRepository
from app.models.filiere import Filiere
from app.schemas.filiere import FiliereCreate, FiliereUpdate


class FiliereRepository(BaseRepository[Filiere, FiliereCreate, FiliereUpdate]):
    """Repository pour les opérations sur les filières."""
    
    def __init__(self):
        super().__init__(Filiere)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Filiere]:
        """
        Récupère une filière par son code.
        
        Args:
            db:  Session de base de données
            code: Code de la filière
        
        Returns:
            La filière trouvée ou None
        """
        return db.query(Filiere).filter(Filiere.code == code).first()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[Filiere]: 
        """
        Récupère une filière par son nom (insensible à la casse).
        
        Args:
            db: Session de base de données
            nom: Nom de la filière
        
        Returns: 
            La filière trouvée ou None
        """
        return db.query(Filiere).filter(func.lower(Filiere.nom) == nom.lower()).first()
    
    def search_by_nom(self, db: Session, search: str, limit: int = 10) -> List[Filiere]:
        """
        Recherche des filières par nom partiel.
        
        Args:
            db: Session de base de données
            search:  Terme de recherche
            limit: Nombre maximum de résultats
        
        Returns:
            Liste des filières correspondantes
        """
        return db.query(Filiere).filter(
            Filiere.nom.ilike(f"%{search}%")
        ).limit(limit).all()
    
    def get_all_ordered(self, db: Session) -> List[Filiere]:
        """
        Récupère toutes les filières ordonnées par nom.
        
        Args:
            db: Session de base de données
        
        Returns:
            Liste des filières
        """
        return db.query(Filiere).order_by(Filiere.nom).all()


# Instance singleton
filiere_repository = FiliereRepository()