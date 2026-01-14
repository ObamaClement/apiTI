"""
Source Donnees Repository
=========================
Opérations de base de données pour les sources de données. 
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.repositories.base import BaseRepository
from app.models.source_donnees import SourceDonnees
from app.schemas.source_donnees import SourceDonneesCreate, SourceDonneesUpdate


class SourceDonneesRepository(BaseRepository[SourceDonnees, SourceDonneesCreate, SourceDonneesUpdate]):
    """Repository pour les opérations sur les sources de données."""
    
    def __init__(self):
        super().__init__(SourceDonnees)
    
    def get_by_code(self, db: Session, code: str) -> Optional[SourceDonnees]:
        """
        Récupère une source par son code.
        
        Args:
            db: Session de base de données
            code: Code de la source
        
        Returns: 
            La source trouvée ou None
        """
        return db.query(SourceDonnees).filter(SourceDonnees.code == code).first()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[SourceDonnees]:
        """
        Récupère une source par son nom (insensible à la casse).
        
        Args:
            db: Session de base de données
            nom:  Nom de la source
        
        Returns:
            La source trouvée ou None
        """
        return db.query(SourceDonnees).filter(
            func.lower(SourceDonnees.nom) == nom.lower()
        ).first()
    
    def get_by_fiabilite(self, db: Session, fiabilite: str) -> List[SourceDonnees]: 
        """
        Récupère les sources par niveau de fiabilité.
        
        Args:
            db: Session de base de données
            fiabilite: Niveau de fiabilité
        
        Returns:
            Liste des sources correspondantes
        """
        return db.query(SourceDonnees).filter(
            SourceDonnees.fiabilite == fiabilite
        ).all()
    
    def get_all_ordered(self, db: Session) -> List[SourceDonnees]:
        """
        Récupère toutes les sources ordonnées par nom. 
        
        Args:
            db: Session de base de données
        
        Returns:
            Liste des sources
        """
        return db.query(SourceDonnees).order_by(SourceDonnees.nom).all()


# Instance singleton
source_donnees_repository = SourceDonneesRepository()