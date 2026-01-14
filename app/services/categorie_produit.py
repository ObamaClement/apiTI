"""
Categorie Produit Service
=========================
Logique métier pour les catégories de produits. 
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session

from app.repositories.categorie_produit import categorie_produit_repository
from app.repositories. produit import produit_repository
from app.models.categorie_produit import CategorieProduit
from app.schemas.categorie_produit import CategorieProduitCreate, CategorieProduitUpdate


class CategorieProduitService:
    """Service pour la gestion des catégories de produits."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[CategorieProduit]:
        """Récupère une catégorie par son ID."""
        return categorie_produit_repository.get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[CategorieProduit]:
        """Récupère une catégorie par son code."""
        return categorie_produit_repository. get_by_code(db, code)
    
    def get_all(self, db: Session) -> List[CategorieProduit]:
        """Récupère toutes les catégories."""
        return categorie_produit_repository.get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[CategorieProduit]: 
        """Récupère une liste paginée de catégories."""
        return categorie_produit_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de catégories."""
        return categorie_produit_repository.count(db)
    
    def create(self, db:  Session, *, obj_in:  CategorieProduitCreate) -> CategorieProduit: 
        """Crée une nouvelle catégorie."""
        return categorie_produit_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: CategorieProduitUpdate
    ) -> Optional[CategorieProduit]: 
        """Met à jour une catégorie."""
        db_obj = categorie_produit_repository.get(db, id)
        if db_obj:
            return categorie_produit_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[CategorieProduit]:
        """Supprime une catégorie."""
        return categorie_produit_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche et filtrage
    # ==========================================
    
    def search(self, db: Session, search: str, limit: int = 10) -> List[CategorieProduit]:
        """Recherche des catégories par nom."""
        return categorie_produit_repository.search_by_nom(db, search, limit)
    
    def get_by_filiere(self, db: Session, filiere_id: int) -> List[CategorieProduit]:
        """Récupère toutes les catégories d'une filière."""
        return categorie_produit_repository.get_by_filiere(db, filiere_id)
    
    # ==========================================
    # Méthodes avec relations
    # ==========================================
    
    def get_produits(self, db: Session, categorie_id: int) -> List[Any]:
        """Récupère tous les produits d'une catégorie."""
        return produit_repository.get_by_categorie(db, categorie_id)
    
    def get_produits_count(self, db: Session, categorie_id: int) -> int:
        """Compte le nombre de produits dans une catégorie."""
        return produit_repository.count_by_categorie(db, categorie_id)
    
    # ==========================================
    # Méthodes de résumé
    # ==========================================
    
    def get_resume(self, db: Session, categorie_id: int) -> Optional[Dict[str, Any]]: 
        """Récupère un résumé complet d'une catégorie."""
        categorie = self.get(db, categorie_id)
        if not categorie:
            return None
        
        return {
            "id": categorie. id,
            "nom": categorie.nom,
            "code":  categorie.code,
            "description": categorie.description,
            "filiere_id": categorie.filiere_id,
            "nombre_produits": self.get_produits_count(db, categorie_id)
        }


# Instance singleton
categorie_produit_service = CategorieProduitService()