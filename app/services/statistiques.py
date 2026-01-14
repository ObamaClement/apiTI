"""
Statistiques Service
====================
Service transversal pour les agrégations, évolutions et comparaisons.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session

from app.repositories.region import region_repository
from app. repositories.departement import departement_repository
from app.repositories.commune import commune_repository
from app. repositories.filiere import filiere_repository
from app.repositories.categorie_produit import categorie_produit_repository
from app.repositories. produit import produit_repository
from app.repositories.production import production_repository
from app. repositories.infrastructure import infrastructure_repository


class StatistiquesService: 
    """Service pour les statistiques et agrégations."""
    
    # ==========================================
    # Statistiques globales
    # ==========================================
    
    def get_statistiques_globales(self, db: Session) -> Dict[str, Any]:
        """
        Récupère les statistiques globales du système.
        
        Returns:
            Dictionnaire avec tous les comptages
        """
        return {
            "total_regions": region_repository.count(db),
            "total_departements": departement_repository.count(db),
            "total_communes": commune_repository.count(db),
            "total_filieres": filiere_repository. count(db),
            "total_categories": categorie_produit_repository.count(db),
            "total_produits": produit_repository.count(db),
            "total_productions": production_repository.count(db),
            "total_infrastructures": infrastructure_repository.count(db),
            "population_totale": region_repository. get_population_totale(db),
            "superficie_totale_km2": region_repository.get_superficie_totale(db)
        }
    
    # ==========================================
    # Statistiques de production
    # ==========================================
    
    def get_production_globale(
        self,
        db: Session,
        *,
        annee: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Récupère les statistiques globales de production.
        
        Args:
            db: Session de base de données
            annee: Année spécifique (optionnel)
        
        Returns:
            Statistiques de production
        """
        return {
            "annee": annee,
            "quantite_totale": production_repository.get_total_quantite(db, annee=annee),
            "valeur_totale_fcfa": production_repository.get_total_valeur(db, annee=annee),
            "nombre_enregistrements": production_repository. count_filtered(db, annee=annee)
        }
    
    def get_evolution_production(
        self,
        db: Session,
        *,
        produit_id: Optional[int] = None,
        region_id: Optional[int] = None,
        annee_debut: Optional[int] = None,
        annee_fin:  Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Récupère l'évolution de la production dans le temps.
        
        Args:
            db: Session de base de données
            produit_id:  Filtrer par produit
            region_id: Filtrer par région
            annee_debut: Année de début
            annee_fin: Année de fin
        
        Returns:
            Évolution avec données par année
        """
        aggregations = production_repository.get_aggregation_par_annee(
            db,
            produit_id=produit_id,
            region_id=region_id,
            annee_debut=annee_debut,
            annee_fin=annee_fin
        )
        
        # Calculer la variation si au moins 2 années
        variation_pourcentage = None
        if len(aggregations) >= 2:
            premiere_annee = aggregations[0]["quantite_totale"]
            derniere_annee = aggregations[-1]["quantite_totale"]
            if premiere_annee and premiere_annee > 0:
                variation_pourcentage = ((derniere_annee - premiere_annee) / premiere_annee) * 100
        
        return {
            "produit_id": produit_id,
            "region_id":  region_id,
            "annee_debut": annee_debut,
            "annee_fin": annee_fin,
            "donnees": aggregations,
            "variation_pourcentage": round(variation_pourcentage, 2) if variation_pourcentage else None
        }
    
    # ==========================================
    # Classements (Top N)
    # ==========================================
    
    def get_top_regions_productrices(
        self,
        db: Session,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Récupère le classement des régions productrices. 
        
        Args:
            db: Session de base de données
            annee: Année spécifique
            produit_id: Produit spécifique
            limit: Nombre de résultats
        
        Returns:
            Classement des régions
        """
        regions = production_repository.get_top_regions(
            db, annee=annee, produit_id=produit_id, limit=limit
        )
        
        # Calculer le total pour les pourcentages
        total_quantite = sum(r["quantite_totale"] for r in regions)
        
        # Ajouter les rangs et pourcentages
        classement = []
        for i, region in enumerate(regions, 1):
            pourcentage = (region["quantite_totale"] / total_quantite * 100) if total_quantite > 0 else 0
            classement.append({
                "rang": i,
                "region_id": region["region_id"],
                "region_nom": region["region_nom"],
                "quantite_totale": region["quantite_totale"],
                "valeur_totale_fcfa":  region["valeur_totale"],
                "pourcentage": round(pourcentage, 2)
            })
        
        return {
            "titre": "Top régions productrices",
            "annee": annee,
            "produit_id": produit_id,
            "total_quantite": total_quantite,
            "classement": classement
        }
    
    def get_top_produits(
        self,
        db:  Session,
        *,
        annee: Optional[int] = None,
        region_id:  Optional[int] = None,
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Récupère le classement des produits.
        
        Args:
            db: Session de base de données
            annee: Année spécifique
            region_id: Région spécifique
            limit: Nombre de résultats
        
        Returns: 
            Classement des produits
        """
        produits = production_repository.get_top_produits(
            db, annee=annee, region_id=region_id, limit=limit
        )
        
        # Calculer le total pour les pourcentages
        total_quantite = sum(p["quantite_totale"] for p in produits)
        
        # Ajouter les rangs et pourcentages
        classement = []
        for i, produit in enumerate(produits, 1):
            pourcentage = (produit["quantite_totale"] / total_quantite * 100) if total_quantite > 0 else 0
            classement. append({
                "rang": i,
                "produit_id": produit["produit_id"],
                "produit_nom": produit["produit_nom"],
                "produit_code": produit["produit_code"],
                "quantite_totale": produit["quantite_totale"],
                "valeur_totale_fcfa": produit["valeur_totale"],
                "pourcentage": round(pourcentage, 2)
            })
        
        return {
            "titre": "Top produits",
            "annee": annee,
            "region_id": region_id,
            "total_quantite": total_quantite,
            "classement": classement
        }
    
    # ==========================================
    # Comparaisons
    # ==========================================
    
    def comparer_annees(
        self,
        db: Session,
        annee_reference: int,
        annee_comparaison: int,
        *,
        produit_id:  Optional[int] = None,
        region_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Compare les productions entre deux années.
        
        Args:
            db: Session de base de données
            annee_reference:  Première année
            annee_comparaison: Deuxième année
            produit_id: Produit spécifique
            region_id:  Région spécifique
        
        Returns:
            Comparaison détaillée
        """
        quantite_ref = production_repository.get_total_quantite(
            db, annee=annee_reference, produit_id=produit_id, region_id=region_id
        )
        quantite_comp = production_repository.get_total_quantite(
            db, annee=annee_comparaison, produit_id=produit_id, region_id=region_id
        )
        
        valeur_ref = production_repository. get_total_valeur(
            db, annee=annee_reference, produit_id=produit_id, region_id=region_id
        )
        valeur_comp = production_repository.get_total_valeur(
            db, annee=annee_comparaison, produit_id=produit_id, region_id=region_id
        )
        
        # Calculer les variations
        variation_quantite = quantite_comp - quantite_ref
        variation_valeur = valeur_comp - valeur_ref
        
        variation_quantite_pct = ((variation_quantite / quantite_ref) * 100) if quantite_ref > 0 else None
        variation_valeur_pct = ((variation_valeur / valeur_ref) * 100) if valeur_ref > 0 else None
        
        return {
            "annee_reference": annee_reference,
            "annee_comparaison": annee_comparaison,
            "produit_id":  produit_id,
            "region_id": region_id,
            "quantite":  {
                "reference": quantite_ref,
                "comparaison": quantite_comp,
                "variation_absolue": variation_quantite,
                "variation_pourcentage":  round(variation_quantite_pct, 2) if variation_quantite_pct else None
            },
            "valeur_fcfa": {
                "reference":  valeur_ref,
                "comparaison": valeur_comp,
                "variation_absolue": variation_valeur,
                "variation_pourcentage": round(variation_valeur_pct, 2) if variation_valeur_pct else None
            }
        }
    
    def comparer_regions(
        self,
        db: Session,
        region_ids: List[int],
        *,
        annee:  Optional[int] = None,
        produit_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Compare les productions entre plusieurs régions.
        
        Args:
            db: Session de base de données
            region_ids: Liste des IDs de régions à comparer
            annee:  Année spécifique
            produit_id: Produit spécifique
        
        Returns:
            Comparaison entre régions
        """
        comparaisons = []
        
        for region_id in region_ids:
            region = region_repository.get(db, region_id)
            if region:
                quantite = production_repository.get_total_quantite(
                    db, annee=annee, produit_id=produit_id, region_id=region_id
                )
                valeur = production_repository.get_total_valeur(
                    db, annee=annee, produit_id=produit_id, region_id=region_id
                )
                
                comparaisons.append({
                    "region_id": region_id,
                    "region_nom": region.nom,
                    "quantite_totale": quantite,
                    "valeur_totale_fcfa": valeur
                })
        
        # Trier par quantité décroissante
        comparaisons.sort(key=lambda x: x["quantite_totale"], reverse=True)
        
        return {
            "annee": annee,
            "produit_id": produit_id,
            "comparaisons": comparaisons
        }
    
    # ==========================================
    # Répartitions
    # ==========================================
    
    def get_repartition_par_filiere(
        self,
        db: Session,
        *,
        annee: Optional[int] = None
    ) -> List[Dict[str, Any]]: 
        """
        Récupère la répartition de la production par filière.
        
        Args:
            db:  Session de base de données
            annee: Année spécifique
        
        Returns:
            Répartition par filière
        """
        filieres = filiere_repository. get_all(db)
        
        repartition = []
        total_quantite = 0
        
        for filiere in filieres:
            # Récupérer les produits de cette filière
            produits = produit_repository.get_by_filiere(db, filiere. id)
            produit_ids = [p.id for p in produits]
            
            # Calculer la quantité totale pour cette filière
            quantite_filiere = 0
            for produit_id in produit_ids: 
                quantite_filiere += production_repository.get_total_quantite(
                    db, annee=annee, produit_id=produit_id
                )
            
            if quantite_filiere > 0:
                repartition.append({
                    "filiere_id": filiere.id,
                    "filiere_nom":  filiere.nom,
                    "filiere_code": filiere.code,
                    "quantite_totale": quantite_filiere,
                    "nombre_produits": len(produit_ids)
                })
                total_quantite += quantite_filiere
        
        # Ajouter les pourcentages
        for item in repartition:
            item["pourcentage"] = round((item["quantite_totale"] / total_quantite * 100), 2) if total_quantite > 0 else 0
        
        # Trier par quantité décroissante
        repartition.sort(key=lambda x: x["quantite_totale"], reverse=True)
        
        return repartition


# Instance singleton
statistiques_service = StatistiquesService()