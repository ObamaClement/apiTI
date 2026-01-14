"""
Region Service
==============
Logique métier pour les régions. 
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
import json

from app.repositories. region import region_repository
from app.repositories.departement import departement_repository
from app.repositories.production import production_repository
from app. models.region import Region
from app.schemas.region import RegionCreate, RegionUpdate
from app.utils.geojson_converter import feature_to_geojson, features_to_collection


class RegionService:
    """Service pour la gestion des régions."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[Region]:
        """Récupère une région par son ID."""
        return region_repository.get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Region]:
        """Récupère une région par son code."""
        return region_repository.get_by_code(db, code)
    
    def get_all(self, db: Session) -> List[Region]:
        """Récupère toutes les régions."""
        return region_repository.get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[Region]:
        """Récupère une liste paginée de régions."""
        return region_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de régions."""
        return region_repository.count(db)
    
    def create(self, db: Session, *, obj_in: RegionCreate) -> Region:
        """Crée une nouvelle région."""
        return region_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: RegionUpdate
    ) -> Optional[Region]: 
        """Met à jour une région."""
        db_obj = region_repository.get(db, id)
        if db_obj: 
            return region_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[Region]:
        """Supprime une région."""
        return region_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche
    # ==========================================
    
    def search(self, db: Session, search:  str, limit: int = 10) -> List[Region]:
        """Recherche des régions par nom."""
        return region_repository. search_by_nom(db, search, limit)
    
    # ==========================================
    # Méthodes avec relations
    # ==========================================
    
    def get_departements(self, db: Session, region_id: int) -> List[Any]:
        """Récupère tous les départements d'une région."""
        return departement_repository. get_by_region(db, region_id)
    
    def get_departements_count(self, db: Session, region_id: int) -> int:
        """Compte le nombre de départements dans une région."""
        return departement_repository.count_by_region(db, region_id)
    
    def get_productions(
        self,
        db: Session,
        region_id: int,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        limit: int = 100
    ) -> List[Any]:
        """Récupère les productions d'une région."""
        return production_repository.get_multi_filtered(
            db,
            region_id=region_id,
            annee=annee,
            produit_id=produit_id,
            limit=limit
        )
    
    def get_productions_stats(
        self,
        db: Session,
        region_id: int,
        *,
        annee: Optional[int] = None
    ) -> Dict[str, Any]:
        """Récupère les statistiques de production d'une région."""
        quantite = production_repository.get_total_quantite(
            db, region_id=region_id, annee=annee
        )
        valeur = production_repository. get_total_valeur(
            db, region_id=region_id, annee=annee
        )
        count = production_repository.count_filtered(
            db, region_id=region_id, annee=annee
        )
        
        return {
            "region_id": region_id,
            "annee": annee,
            "quantite_totale": quantite,
            "valeur_totale_fcfa": valeur,
            "nombre_productions": count
        }
    
    # ==========================================
    # Méthodes GeoJSON
    # ==========================================
    
    def get_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]: 
        """Récupère une région au format GeoJSON Feature."""
        result = region_repository.get_with_geom(db, id)
        if result:
            region = result["region"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": region.id,
                "nom": region.nom,
                "code_region": region.code_region,
                "chef_lieu": region.chef_lieu,
                "population": region.population,
                "superficie_km2": region.superficie_km2
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            return {
                "type":  "Feature",
                "id": region.id,
                "properties": properties,
                "geometry": geometry
            }
        return None
    
    def get_all_geojson(self, db: Session) -> Dict[str, Any]:
        """Récupère toutes les régions au format GeoJSON FeatureCollection."""
        results = region_repository.get_all_with_geom(db)
        
        features = []
        for result in results:
            region = result["region"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": region.id,
                "nom": region.nom,
                "code_region": region.code_region,
                "chef_lieu": region.chef_lieu,
                "population": region.population,
                "superficie_km2": region.superficie_km2
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type": "Feature",
                "id": region.id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type":  "FeatureCollection",
            "features": features
        }
    
    # ==========================================
    # Méthodes statistiques
    # ==========================================
    
    def get_population_totale(self, db: Session) -> int:
        """Récupère la population totale de toutes les régions."""
        return region_repository.get_population_totale(db)
    
    def get_superficie_totale(self, db:  Session) -> float:
        """Récupère la superficie totale de toutes les régions."""
        return region_repository. get_superficie_totale(db)


# Instance singleton
region_service = RegionService()