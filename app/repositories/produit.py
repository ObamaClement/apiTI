"""
Produit Repository
==================
Opérations de base de données pour les produits.
"""

from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func

from app.repositories.base import BaseRepository
from app.models.produit import Produit
from app.models.categorie_produit import CategorieProduit
from app.schemas.produit import ProduitCreate, ProduitUpdate


class ProduitRepository(BaseRepository[Produit, ProduitCreate, ProduitUpdate]):
    """Repository pour les opérations sur les produits."""
    
    def __init__(self):
        super().__init__(Produit)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Produit]:
        """
        Récupère un produit par son code.
        
        Args:
            db: Session de base de données
            code: Code du produit
        
        Returns:
            Le produit trouvé ou None
        """
        return db.query(Produit).filter(Produit.code == code).first()
    
    def get_by_categorie(self, db: Session, categorie_id: int) -> List[Produit]:
        """
        Récupère tous les produits d'une catégorie.
        
        Args:
            db: Session de base de données
            categorie_id: ID de la catégorie
        
        Returns:
            Liste des produits de la catégorie
        """
        return db.query(Produit).filter(
            Produit.categorie_id == categorie_id
        ).order_by(Produit. nom).all()
    
    def get_by_filiere(self, db: Session, filiere_id: int) -> List[Produit]:
        """
        Récupère tous les produits d'une filière (via les catégories).
        
        Args:
            db: Session de base de données
            filiere_id: ID de la filière
        
        Returns:
            Liste des produits de la filière
        """
        return db.query(Produit).join(
            CategorieProduit,
            Produit.categorie_id == CategorieProduit.id
        ).filter(
            CategorieProduit.filiere_id == filiere_id
        ).order_by(Produit.nom).all()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[Produit]:
        """
        Récupère un produit par son nom.
        
        Args:
            db:  Session de base de données
            nom: Nom du produit
        
        Returns:
            Le produit trouvé ou None
        """
        return db.query(Produit).filter(
            func.lower(Produit. nom) == nom.lower()
        ).first()
    
    def search_by_nom(
        self,
        db: Session,
        search: str,
        limit:  int = 10,
        categorie_id: Optional[int] = None,
        filiere_id: Optional[int] = None
    ) -> List[Produit]:
        """
        Recherche des produits par nom partiel.
        
        Args:
            db: Session de base de données
            search: Terme de recherche
            limit: Nombre maximum de résultats
            categorie_id: Filtrer par catégorie (optionnel)
            filiere_id:  Filtrer par filière (optionnel)
        
        Returns: 
            Liste des produits correspondants
        """
        query = db.query(Produit).filter(
            Produit.nom.ilike(f"%{search}%")
        )
        
        if categorie_id is not None:
            query = query.filter(Produit.categorie_id == categorie_id)
        
        if filiere_id is not None:
            query = query.join(
                CategorieProduit,
                Produit. categorie_id == CategorieProduit.id
            ).filter(CategorieProduit.filiere_id == filiere_id)
        
        return query.limit(limit).all()
    
    def get_with_categorie(self, db: Session, id: int) -> Optional[Produit]:
        """
        Récupère un produit avec sa catégorie.
        
        Args:
            db: Session de base de données
            id:  ID du produit
        
        Returns:
            Le produit avec sa catégorie ou None
        """
        return db.query(Produit).options(
            joinedload(Produit.categorie)
        ).filter(Produit.id == id).first()
    
    def count_by_categorie(self, db: Session, categorie_id: int) -> int:
        """
        Compte le nombre de produits dans une catégorie. 
        
        Args:
            db: Session de base de données
            categorie_id: ID de la catégorie
        
        Returns:
            Nombre de produits
        """
        return db.query(Produit).filter(
            Produit.categorie_id == categorie_id
        ).count()
    
    def count_by_filiere(self, db: Session, filiere_id: int) -> int:
        """
        Compte le nombre de produits dans une filière. 
        
        Args:
            db: Session de base de données
            filiere_id: ID de la filière
        
        Returns: 
            Nombre de produits
        """
        return db.query(Produit).join(
            CategorieProduit,
            Produit. categorie_id == CategorieProduit.id
        ).filter(CategorieProduit.filiere_id == filiere_id).count()


# Instance singleton
produit_repository = ProduitRepository()