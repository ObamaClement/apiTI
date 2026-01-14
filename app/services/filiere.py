"""
Filiere Service
===============
Logique métier pour les filières.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy. orm import Session

from app.repositories.filiere import filiere_repository
from app. repositories.categorie_produit import categorie_produit_repository
from app. repositories.produit import produit_repository
from app.repositories.bassin_production import bassin_production_repository
from app.models. filiere import Filiere
from app.schemas.filiere import FiliereCreate, FiliereUpdate


class FiliereService:
    """Service pour la gestion des filières."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[Filiere]:
        """Récupère une filière par son ID."""
        return filiere_repository.get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Filiere]:
        """Récupère une filière par son code."""
        return filiere_repository.get_by_code(db, code)
    
    def get_all(self, db:  Session) -> List[Filiere]:
        """Récupère toutes les filières."""
        return filiere_repository.get_all_ordered(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[Filiere]:
        """Récupère une liste paginée de filières."""
        return filiere_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de filières."""
        return filiere_repository.count(db)
    
    def create(self, db: Session, *, obj_in: FiliereCreate) -> Filiere:
        """Crée une nouvelle filière."""
        return filiere_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: FiliereUpdate
    ) -> Optional[Filiere]:
        """Met à jour une filière."""
        db_obj = filiere_repository.get(db, id)
        if db_obj: 
            return filiere_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id:  int) -> Optional[Filiere]:
        """Supprime une filière."""
        return filiere_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche
    # ==========================================
    
    def search(self, db: Session, search: str, limit: int = 10) -> List[Filiere]: 
        """Recherche des filières par nom."""
        return filiere_repository.search_by_nom(db, search, limit)
    
    # ==========================================
    # Méthodes avec relations
    # ==========================================
    
    def get_categories(self, db: Session, filiere_id: int) -> List[Any]:
        """Récupère toutes les catégories d'une filière."""
        return categorie_produit_repository.get_by_filiere(db, filiere_id)
    
    def get_categories_count(self, db: Session, filiere_id: int) -> int:
        """Compte le nombre de catégories dans une filière."""
        return categorie_produit_repository.count_by_filiere(db, filiere_id)
    
    def get_produits(self, db: Session, filiere_id: int) -> List[Any]:
        """Récupère tous les produits d'une filière."""
        return produit_repository.get_by_filiere(db, filiere_id)
    
    def get_produits_count(self, db:  Session, filiere_id: int) -> int:
        """Compte le nombre de produits dans une filière."""
        return produit_repository.count_by_filiere(db, filiere_id)
    
    def get_bassins(self, db: Session, filiere_id: int) -> List[Any]:
        """Récupère tous les bassins de production d'une filière."""
        return bassin_production_repository. get_by_filiere(db, filiere_id)
    
    def get_bassins_count(self, db: Session, filiere_id: int) -> int:
        """Compte le nombre de bassins dans une filière."""
        return bassin_production_repository.count_by_filiere(db, filiere_id)
    
    # ==========================================
    # Méthodes de résumé
    # ==========================================
    
    def get_resume(self, db: Session, filiere_id: int) -> Optional[Dict[str, Any]]: 
        """Récupère un résumé complet d'une filière."""
        filiere = self.get(db, filiere_id)
        if not filiere:
            return None
        
        return {
            "id": filiere.id,
            "nom": filiere.nom,
            "code":  filiere.code,
            "description": filiere.description,
            "nombre_categories": self.get_categories_count(db, filiere_id),
            "nombre_produits": self. get_produits_count(db, filiere_id),
            "nombre_bassins": self. get_bassins_count(db, filiere_id)
        }
    
    def get_all_with_stats(self, db: Session) -> List[Dict[str, Any]]:
        """Récupère toutes les filières avec leurs statistiques."""
        filieres = self.get_all(db)
        result = []
        
        for filiere in filieres:
            result.append({
                "id":  filiere.id,
                "nom": filiere.nom,
                "code": filiere.code,
                "description": filiere.description,
                "nombre_categories": self.get_categories_count(db, filiere.id),
                "nombre_produits": self.get_produits_count(db, filiere.id),
                "nombre_bassins": self.get_bassins_count(db, filiere.id)
            })
        
        return result


# Instance singleton
filiere_service = FiliereService()