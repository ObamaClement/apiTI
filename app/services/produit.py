"""
Produit Service
===============
Logique métier pour les produits.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session

from app.repositories.produit import produit_repository
from app. repositories.production import production_repository
from app. models.produit import Produit
from app.schemas.produit import ProduitCreate, ProduitUpdate


class ProduitService:
    """Service pour la gestion des produits."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[Produit]:
        """Récupère un produit par son ID."""
        return produit_repository.get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Produit]:
        """Récupère un produit par son code."""
        return produit_repository.get_by_code(db, code)
    
    def get_all(self, db: Session) -> List[Produit]:
        """Récupère tous les produits."""
        return produit_repository. get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[Produit]:
        """Récupère une liste paginée de produits."""
        return produit_repository. get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de produits."""
        return produit_repository.count(db)
    
    def create(self, db: Session, *, obj_in: ProduitCreate) -> Produit:
        """Crée un nouveau produit."""
        return produit_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: ProduitUpdate
    ) -> Optional[Produit]:
        """Met à jour un produit."""
        db_obj = produit_repository.get(db, id)
        if db_obj:
            return produit_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[Produit]:
        """Supprime un produit."""
        return produit_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche et filtrage
    # ==========================================
    
    def search(
        self,
        db: Session,
        search: str,
        limit: int = 10,
        categorie_id: Optional[int] = None,
        filiere_id: Optional[int] = None
    ) -> List[Produit]:
        """Recherche des produits par nom."""
        return produit_repository. search_by_nom(
            db, search, limit, categorie_id, filiere_id
        )
    
    def get_by_categorie(self, db: Session, categorie_id: int) -> List[Produit]: 
        """Récupère tous les produits d'une catégorie."""
        return produit_repository.get_by_categorie(db, categorie_id)
    
    def get_by_filiere(self, db: Session, filiere_id: int) -> List[Produit]: 
        """Récupère tous les produits d'une filière."""
        return produit_repository.get_by_filiere(db, filiere_id)
    
    # ==========================================
    # Méthodes avec relations
    # ==========================================
    
    def get_with_categorie(self, db: Session, id: int) -> Optional[Produit]:
        """Récupère un produit avec sa catégorie."""
        return produit_repository.get_with_categorie(db, id)
    
    def get_productions(
        self,
        db: Session,
        produit_id: int,
        *,
        annee: Optional[int] = None,
        region_id: Optional[int] = None,
        limit: int = 100
    ) -> List[Any]:
        """Récupère les productions d'un produit."""
        return production_repository. get_multi_filtered(
            db,
            produit_id=produit_id,
            annee=annee,
            region_id=region_id,
            limit=limit
        )
    
    def get_productions_count(
        self,
        db: Session,
        produit_id: int,
        *,
        annee: Optional[int] = None
    ) -> int:
        """Compte le nombre de productions d'un produit."""
        return production_repository.count_filtered(
            db,
            produit_id=produit_id,
            annee=annee
        )
    
    # ==========================================
    # Méthodes statistiques
    # ==========================================
    
    def get_production_totale(
        self,
        db: Session,
        produit_id: int,
        *,
        annee: Optional[int] = None
    ) -> float:
        """Récupère la quantité totale produite pour un produit."""
        return production_repository.get_total_quantite(
            db,
            produit_id=produit_id,
            annee=annee
        )
    
    def get_valeur_totale(
        self,
        db: Session,
        produit_id: int,
        *,
        annee: Optional[int] = None
    ) -> float:
        """Récupère la valeur totale en FCFA pour un produit."""
        return production_repository.get_total_valeur(
            db,
            produit_id=produit_id,
            annee=annee
        )
    
    def get_evolution_production(
        self,
        db: Session,
        produit_id: int,
        *,
        annee_debut: Optional[int] = None,
        annee_fin:  Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Récupère l'évolution de la production d'un produit par année."""
        return production_repository. get_aggregation_par_annee(
            db,
            produit_id=produit_id,
            annee_debut=annee_debut,
            annee_fin=annee_fin
        )
    
    def get_repartition_regionale(
        self,
        db: Session,
        produit_id: int,
        *,
        annee:  Optional[int] = None
    ) -> List[Dict[str, Any]]: 
        """Récupère la répartition régionale de la production d'un produit."""
        return production_repository.get_aggregation_par_region(
            db,
            produit_id=produit_id,
            annee=annee
        )
    
    # ==========================================
    # Méthodes de résumé
    # ==========================================
    
    def get_resume(
        self,
        db: Session,
        produit_id:  int,
        *,
        annee: Optional[int] = None
    ) -> Optional[Dict[str, Any]]:
        """Récupère un résumé complet d'un produit."""
        produit = self.get_with_categorie(db, produit_id)
        if not produit:
            return None
        
        return {
            "id": produit.id,
            "nom": produit.nom,
            "code":  produit.code,
            "nom_scientifique": produit.nom_scientifique,
            "unite_mesure": produit.unite_mesure,
            "categorie_id": produit.categorie_id,
            "categorie_nom": produit.categorie.nom if produit.categorie else None,
            "annee":  annee,
            "quantite_totale": self.get_production_totale(db, produit_id, annee=annee),
            "valeur_totale_fcfa": self.get_valeur_totale(db, produit_id, annee=annee),
            "nombre_productions": self.get_productions_count(db, produit_id, annee=annee)
        }


# Instance singleton
produit_service = ProduitService()