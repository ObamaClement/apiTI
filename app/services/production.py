"""
Production Service
==================
Logique métier pour les productions. 
Service le plus complexe avec filtres multiples et agrégations.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session

from app.repositories.production import production_repository
from app.models. production import Production
from app.schemas.production import ProductionCreate, ProductionUpdate


class ProductionService:
    """Service pour la gestion des productions."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id:  int) -> Optional[Production]: 
        """Récupère une production par son ID."""
        return production_repository.get(db, id)
    
    def get_with_relations(self, db: Session, id: int) -> Optional[Production]: 
        """Récupère une production avec toutes ses relations."""
        return production_repository.get_with_relations(db, id)
    
    def get_all(self, db: Session) -> List[Production]:
        """Récupère toutes les productions."""
        return production_repository.get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[Production]:
        """Récupère une liste paginée de productions."""
        return production_repository. get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de productions."""
        return production_repository. count(db)
    
    def create(self, db: Session, *, obj_in: ProductionCreate) -> Production:
        """Crée une nouvelle production."""
        return production_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: ProductionUpdate
    ) -> Optional[Production]: 
        """Met à jour une production."""
        db_obj = production_repository.get(db, id)
        if db_obj: 
            return production_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[Production]:
        """Supprime une production."""
        return production_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de récupération avec filtres
    # ==========================================
    
    def get_filtered(
        self,
        db:  Session,
        *,
        skip: int = 0,
        limit: int = 100,
        annee: Optional[int] = None,
        annee_debut: Optional[int] = None,
        annee_fin: Optional[int] = None,
        produit_id: Optional[int] = None,
        categorie_id: Optional[int] = None,
        filiere_id: Optional[int] = None,
        region_id: Optional[int] = None,
        departement_id: Optional[int] = None,
        commune_id: Optional[int] = None,
        saison:  Optional[str] = None,
        order_by: str = "annee",
        order_desc: bool = True
    ) -> List[Production]: 
        """Récupère les productions avec filtres multiples."""
        return production_repository.get_multi_filtered(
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
            saison=saison,
            order_by=order_by,
            order_desc=order_desc
        )
    
    def count_filtered(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        annee_debut:  Optional[int] = None,
        annee_fin: Optional[int] = None,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None,
        departement_id: Optional[int] = None,
        commune_id: Optional[int] = None
    ) -> int:
        """Compte les productions avec filtres."""
        return production_repository.count_filtered(
            db,
            annee=annee,
            annee_debut=annee_debut,
            annee_fin=annee_fin,
            produit_id=produit_id,
            region_id=region_id,
            departement_id=departement_id,
            commune_id=commune_id
        )
    
    # ==========================================
    # Méthodes d'agrégation
    # ==========================================
    
    def get_total_quantite(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None
    ) -> float:
        """Calcule la quantité totale produite."""
        return production_repository.get_total_quantite(
            db, annee=annee, produit_id=produit_id, region_id=region_id
        )
    
    def get_total_valeur(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None
    ) -> float:
        """Calcule la valeur totale en FCFA."""
        return production_repository.get_total_valeur(
            db, annee=annee, produit_id=produit_id, region_id=region_id
        )
    
    def get_aggregation_par_annee(
        self,
        db: Session,
        *,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None,
        annee_debut: Optional[int] = None,
        annee_fin:  Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Agrège les productions par année."""
        return production_repository.get_aggregation_par_annee(
            db,
            produit_id=produit_id,
            region_id=region_id,
            annee_debut=annee_debut,
            annee_fin=annee_fin
        )
    
    def get_aggregation_par_region(
        self,
        db: Session,
        *,
        annee:  Optional[int] = None,
        produit_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Agrège les productions par région."""
        return production_repository.get_aggregation_par_region(
            db, annee=annee, produit_id=produit_id
        )
    
    def get_aggregation_par_produit(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        region_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Agrège les productions par produit."""
        return production_repository.get_aggregation_par_produit(
            db, annee=annee, region_id=region_id
        )
    
    # ==========================================
    # Méthodes de classement (Top N)
    # ==========================================
    
    def get_top_regions(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]: 
        """Récupère le top N des régions productrices."""
        return production_repository.get_top_regions(
            db, annee=annee, produit_id=produit_id, limit=limit
        )
    
    def get_top_produits(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        region_id: Optional[int] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]: 
        """Récupère le top N des produits."""
        return production_repository.get_top_produits(
            db, annee=annee, region_id=region_id, limit=limit
        )
    
    # ==========================================
    # Méthodes utilitaires
    # ==========================================
    
    def get_annees_disponibles(self, db: Session) -> List[int]:
        """Récupère la liste des années disponibles."""
        return production_repository.get_annees_disponibles(db)
    
    def get_saisons_disponibles(self, db: Session) -> List[str]:
        """Récupère la liste des saisons disponibles."""
        return production_repository.get_saisons_disponibles(db)
    
    # ==========================================
    # Méthodes de résumé
    # ==========================================
    
    def get_resume_global(
        self,
        db: Session,
        *,
        annee: Optional[int] = None
    ) -> Dict[str, Any]:
        """Récupère un résumé global des productions."""
        return {
            "annee": annee,
            "quantite_totale": self.get_total_quantite(db, annee=annee),
            "valeur_totale_fcfa": self.get_total_valeur(db, annee=annee),
            "nombre_productions": self.count_filtered(db, annee=annee),
            "annees_disponibles": self.get_annees_disponibles(db),
            "saisons_disponibles": self.get_saisons_disponibles(db)
        }


# Instance singleton
production_service = ProductionService()