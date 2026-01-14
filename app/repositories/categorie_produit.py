"""
Categorie Produit Repository
============================
Opérations de base de données pour les catégories de produits.
"""

from typing import List, Optional
from sqlalchemy. orm import Session
from sqlalchemy import func

from app.repositories.base import BaseRepository
from app.models.categorie_produit import CategorieProduit
from app.schemas.categorie_produit import CategorieProduitCreate, CategorieProduitUpdate


class CategorieProduitRepository(BaseRepository[CategorieProduit, CategorieProduitCreate, CategorieProduitUpdate]):
    """Repository pour les opérations sur les catégories de produits."""
    
    def __init__(self):
        super().__init__(CategorieProduit)
    
    def get_by_code(self, db: Session, code: str) -> Optional[CategorieProduit]:
        """
        Récupère une catégorie par son code.
        
        Args:
            db: Session de base de données
            code: Code de la catégorie
        
        Returns:
            La catégorie trouvée ou None
        """
        return db.query(CategorieProduit).filter(
            CategorieProduit. code == code
        ).first()
    
    def get_by_filiere(self, db: Session, filiere_id: int) -> List[CategorieProduit]:
        """
        Récupère toutes les catégories d'une filière.
        
        Args:
            db: Session de base de données
            filiere_id: ID de la filière
        
        Returns:
            Liste des catégories de la filière
        """
        return db.query(CategorieProduit).filter(
            CategorieProduit.filiere_id == filiere_id
        ).order_by(CategorieProduit.nom).all()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[CategorieProduit]:
        """
        Récupère une catégorie par son nom. 
        
        Args:
            db: Session de base de données
            nom: Nom de la catégorie
        
        Returns: 
            La catégorie trouvée ou None
        """
        return db.query(CategorieProduit).filter(
            func.lower(CategorieProduit.nom) == nom.lower()
        ).first()
    
    def search_by_nom(self, db: Session, search: str, limit: int = 10) -> List[CategorieProduit]:
        """
        Recherche des catégories par nom partiel.
        
        Args:
            db:  Session de base de données
            search: Terme de recherche
            limit: Nombre maximum de résultats
        
        Returns: 
            Liste des catégories correspondantes
        """
        return db. query(CategorieProduit).filter(
            CategorieProduit.nom.ilike(f"%{search}%")
        ).limit(limit).all()
    
    def count_by_filiere(self, db: Session, filiere_id: int) -> int:
        """
        Compte le nombre de catégories dans une filière. 
        
        Args:
            db: Session de base de données
            filiere_id: ID de la filière
        
        Returns:
            Nombre de catégories
        """
        return db.query(CategorieProduit).filter(
            CategorieProduit.filiere_id == filiere_id
        ).count()


# Instance singleton
categorie_produit_repository = CategorieProduitRepository()