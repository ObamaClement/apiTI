"""
Production Repository
=====================
Opérations de base de données pour les productions.
Repository le plus complexe avec filtres multiples et agrégations.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy. orm import Session, joinedload
from sqlalchemy import func, and_, desc, asc

from app.repositories.base import BaseRepository
from app.models.production import Production
from app.models.produit import Produit
from app.models.categorie_produit import CategorieProduit
from app.models.region import Region
from app.models. departement import Departement
from app.models.commune import Commune
from app.schemas.production import ProductionCreate, ProductionUpdate


class ProductionRepository(BaseRepository[Production, ProductionCreate, ProductionUpdate]):
    """Repository pour les opérations sur les productions."""
    
    def __init__(self):
        super().__init__(Production)
    
    # ==========================================
    # Méthodes de récupération avec filtres
    # ==========================================
    
    def get_multi_filtered(
        self,
        db: Session,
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
        """
        Récupère les productions avec filtres multiples. 
        
        Args:
            db: Session de base de données
            skip: Nombre d'éléments à sauter
            limit: Nombre maximum d'éléments
            annee: Année spécifique
            annee_debut: Année de début (plage)
            annee_fin: Année de fin (plage)
            produit_id:  Filtrer par produit
            categorie_id: Filtrer par catégorie
            filiere_id: Filtrer par filière
            region_id:  Filtrer par région
            departement_id: Filtrer par département
            commune_id: Filtrer par commune
            saison:  Filtrer par saison
            order_by: Champ de tri
            order_desc: Tri descendant
        
        Returns: 
            Liste des productions filtrées
        """
        query = db.query(Production)
        
        # Filtre par année
        if annee is not None:
            query = query.filter(Production.annee == annee)
        elif annee_debut is not None or annee_fin is not None: 
            if annee_debut is not None: 
                query = query.filter(Production.annee >= annee_debut)
            if annee_fin is not None:
                query = query.filter(Production.annee <= annee_fin)
        
        # Filtre par produit
        if produit_id is not None:
            query = query.filter(Production.produit_id == produit_id)
        
        # Filtre par catégorie (via produit)
        if categorie_id is not None:
            query = query.join(
                Produit, Production.produit_id == Produit.id
            ).filter(Produit.categorie_id == categorie_id)
        
        # Filtre par filière (via produit et catégorie)
        if filiere_id is not None: 
            query = query.join(
                Produit, Production.produit_id == Produit. id
            ).join(
                CategorieProduit, Produit.categorie_id == CategorieProduit.id
            ).filter(CategorieProduit. filiere_id == filiere_id)
        
        # Filtres géographiques
        if region_id is not None:
            query = query.filter(Production.region_id == region_id)
        
        if departement_id is not None:
            query = query. filter(Production.departement_id == departement_id)
        
        if commune_id is not None:
            query = query. filter(Production.commune_id == commune_id)
        
        # Filtre par saison
        if saison is not None:
            query = query.filter(Production.saison == saison)
        
        # Tri
        if hasattr(Production, order_by):
            column = getattr(Production, order_by)
            query = query.order_by(desc(column) if order_desc else asc(column))
        
        return query.offset(skip).limit(limit).all()
    
    def count_filtered(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        annee_debut: Optional[int] = None,
        annee_fin:  Optional[int] = None,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None,
        departement_id: Optional[int] = None,
        commune_id: Optional[int] = None
    ) -> int:
        """
        Compte les productions avec filtres. 
        
        Args:
            db: Session de base de données
            (mêmes filtres que get_multi_filtered)
        
        Returns:
            Nombre de productions
        """
        query = db.query(Production)
        
        if annee is not None:
            query = query.filter(Production. annee == annee)
        elif annee_debut is not None or annee_fin is not None:
            if annee_debut is not None:
                query = query.filter(Production.annee >= annee_debut)
            if annee_fin is not None:
                query = query.filter(Production.annee <= annee_fin)
        
        if produit_id is not None: 
            query = query.filter(Production.produit_id == produit_id)
        
        if region_id is not None: 
            query = query.filter(Production.region_id == region_id)
        
        if departement_id is not None: 
            query = query.filter(Production.departement_id == departement_id)
        
        if commune_id is not None: 
            query = query.filter(Production.commune_id == commune_id)
        
        return query. count()
    
    # ==========================================
    # Méthodes d'agrégation
    # ==========================================
    
    def get_total_quantite(
        self,
        db:  Session,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None
    ) -> float:
        """
        Calcule la quantité totale produite.
        
        Args:
            db: Session de base de données
            annee: Filtrer par année
            produit_id: Filtrer par produit
            region_id: Filtrer par région
        
        Returns:
            Quantité totale
        """
        query = db. query(func.sum(Production.quantite))
        
        if annee is not None:
            query = query.filter(Production.annee == annee)
        
        if produit_id is not None:
            query = query. filter(Production.produit_id == produit_id)
        
        if region_id is not None:
            query = query. filter(Production.region_id == region_id)
        
        result = query.scalar()
        return result or 0.0
    
    def get_total_valeur(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        region_id:  Optional[int] = None
    ) -> float:
        """
        Calcule la valeur totale en FCFA.
        
        Args:
            db: Session de base de données
            annee:  Filtrer par année
            produit_id: Filtrer par produit
            region_id:  Filtrer par région
        
        Returns:
            Valeur totale en FCFA
        """
        query = db.query(func. sum(Production.valeur_fcfa))
        
        if annee is not None:
            query = query.filter(Production.annee == annee)
        
        if produit_id is not None:
            query = query. filter(Production.produit_id == produit_id)
        
        if region_id is not None:
            query = query. filter(Production.region_id == region_id)
        
        result = query.scalar()
        return result or 0.0
    
    def get_aggregation_par_annee(
        self,
        db: Session,
        *,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None,
        annee_debut: Optional[int] = None,
        annee_fin:  Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Agrège les productions par année.
        
        Args:
            db:  Session de base de données
            produit_id: Filtrer par produit
            region_id:  Filtrer par région
            annee_debut: Année de début
            annee_fin:  Année de fin
        
        Returns:
            Liste des agrégations par année
        """
        query = db.query(
            Production.annee,
            func. sum(Production.quantite).label("quantite_totale"),
            func.sum(Production. valeur_fcfa).label("valeur_totale"),
            func.sum(Production.superficie_ha).label("superficie_totale"),
            func.count(Production.id).label("nombre_enregistrements")
        )
        
        if produit_id is not None:
            query = query. filter(Production.produit_id == produit_id)
        
        if region_id is not None:
            query = query. filter(Production.region_id == region_id)
        
        if annee_debut is not None:
            query = query.filter(Production.annee >= annee_debut)
        
        if annee_fin is not None: 
            query = query.filter(Production.annee <= annee_fin)
        
        results = query.group_by(Production.annee).order_by(Production.annee).all()
        
        return [
            {
                "annee": r.annee,
                "quantite_totale": r.quantite_totale or 0,
                "valeur_totale": r.valeur_totale or 0,
                "superficie_totale": r.superficie_totale or 0,
                "nombre_enregistrements": r.nombre_enregistrements
            }
            for r in results
        ]
    
    def get_aggregation_par_region(
        self,
        db: Session,
        *,
        annee:  Optional[int] = None,
        produit_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Agrège les productions par région.
        
        Args:
            db: Session de base de données
            annee: Filtrer par année
            produit_id: Filtrer par produit
        
        Returns:
            Liste des agrégations par région
        """
        query = db.query(
            Production.region_id,
            Region.nom. label("region_nom"),
            func.sum(Production.quantite).label("quantite_totale"),
            func.sum(Production.valeur_fcfa).label("valeur_totale")
        ).join(
            Region, Production.region_id == Region. id
        )
        
        if annee is not None: 
            query = query.filter(Production.annee == annee)
        
        if produit_id is not None:
            query = query.filter(Production.produit_id == produit_id)
        
        results = query. group_by(
            Production.region_id, Region.nom
        ).order_by(desc("quantite_totale")).all()
        
        return [
            {
                "region_id": r.region_id,
                "region_nom": r. region_nom,
                "quantite_totale": r.quantite_totale or 0,
                "valeur_totale": r.valeur_totale or 0
            }
            for r in results
        ]
    
    def get_aggregation_par_produit(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        region_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Agrège les productions par produit.
        
        Args:
            db: Session de base de données
            annee: Filtrer par année
            region_id: Filtrer par région
        
        Returns:
            Liste des agrégations par produit
        """
        query = db.query(
            Production.produit_id,
            Produit. nom.label("produit_nom"),
            Produit.code. label("produit_code"),
            func.sum(Production.quantite).label("quantite_totale"),
            func.sum(Production.valeur_fcfa).label("valeur_totale")
        ).join(
            Produit, Production.produit_id == Produit.id
        )
        
        if annee is not None:
            query = query.filter(Production.annee == annee)
        
        if region_id is not None:
            query = query.filter(Production.region_id == region_id)
        
        results = query.group_by(
            Production.produit_id, Produit.nom, Produit.code
        ).order_by(desc("quantite_totale")).all()
        
        return [
            {
                "produit_id": r.produit_id,
                "produit_nom": r.produit_nom,
                "produit_code": r.produit_code,
                "quantite_totale": r.quantite_totale or 0,
                "valeur_totale": r.valeur_totale or 0
            }
            for r in results
        ]
    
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
        """
        Récupère le top N des régions productrices.
        
        Args:
            db: Session de base de données
            annee:  Filtrer par année
            produit_id: Filtrer par produit
            limit: Nombre de résultats
        
        Returns:
            Liste des top régions
        """
        aggregations = self.get_aggregation_par_region(
            db, annee=annee, produit_id=produit_id
        )
        return aggregations[:limit]
    
    def get_top_produits(
        self,
        db:  Session,
        *,
        annee: Optional[int] = None,
        region_id:  Optional[int] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Récupère le top N des produits. 
        
        Args:
            db: Session de base de données
            annee: Filtrer par année
            region_id:  Filtrer par région
            limit:  Nombre de résultats
        
        Returns:
            Liste des top produits
        """
        aggregations = self.get_aggregation_par_produit(
            db, annee=annee, region_id=region_id
        )
        return aggregations[:limit]
    
    # ==========================================
    # Méthodes utilitaires
    # ==========================================
    
    def get_annees_disponibles(self, db: Session) -> List[int]:
        """
        Récupère la liste des années disponibles.
        
        Args:
            db:  Session de base de données
        
        Returns:
            Liste des années triées
        """
        results = db.query(Production.annee).distinct().order_by(Production.annee).all()
        return [r[0] for r in results]
    
    def get_saisons_disponibles(self, db: Session) -> List[str]:
        """
        Récupère la liste des saisons disponibles.
        
        Args:
            db: Session de base de données
        
        Returns:
            Liste des saisons
        """
        results = db. query(Production.saison).distinct().all()
        return [r[0] for r in results if r[0] is not None]
    
    def get_with_relations(self, db: Session, id: int) -> Optional[Production]: 
        """
        Récupère une production avec toutes ses relations.
        
        Args:
            db: Session de base de données
            id: ID de la production
        
        Returns:
            Production avec relations ou None
        """
        return db.query(Production).options(
            joinedload(Production.produit),
            joinedload(Production. region),
            joinedload(Production.departement),
            joinedload(Production.commune)
        ).filter(Production.id == id).first()


# Instance singleton
production_repository = ProductionRepository()