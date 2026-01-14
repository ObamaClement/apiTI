"""
Departement Service
===================
Logique métier pour les départements.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy. orm import Session
import json

from app.repositories.departement import departement_repository
from app. repositories.commune import commune_repository
from app. repositories.production import production_repository
from app. models.departement import Departement
from app.schemas.departement import DepartementCreate, DepartementUpdate


class DepartementService:
    """Service pour la gestion des départements."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id:  int) -> Optional[Departement]:
        """Récupère un département par son ID."""
        return departement_repository.get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Departement]: 
        """Récupère un département par son code."""
        return departement_repository. get_by_code(db, code)
    
    def get_all(self, db: Session) -> List[Departement]: 
        """Récupère tous les départements."""
        return departement_repository.get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[Departement]:
        """Récupère une liste paginée de départements."""
        return departement_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de départements."""
        return departement_repository.count(db)
    
    def create(self, db: Session, *, obj_in: DepartementCreate) -> Departement:
        """Crée un nouveau département."""
        return departement_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: DepartementUpdate
    ) -> Optional[Departement]:
        """Met à jour un département."""
        db_obj = departement_repository. get(db, id)
        if db_obj:
            return departement_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db:  Session, *, id: int) -> Optional[Departement]: 
        """Supprime un département."""
        return departement_repository. delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche et filtrage
    # ==========================================
    
    def search(self, db: Session, search: str, limit: int = 10) -> List[Departement]: 
        """Recherche des départements par nom."""
        return departement_repository.search_by_nom(db, search, limit)
    
    def get_by_region(self, db: Session, region_id: int) -> List[Departement]:
        """Récupère tous les départements d'une région."""
        return departement_repository. get_by_region(db, region_id)
    
    # ==========================================
    # Méthodes avec relations
    # ==========================================
    
    def get_communes(self, db: Session, departement_id: int) -> List[Any]:
        """Récupère toutes les communes d'un département."""
        return commune_repository.get_by_departement(db, departement_id)
    
    def get_communes_count(self, db: Session, departement_id:  int) -> int:
        """Compte le nombre de communes dans un département."""
        return commune_repository.count_by_departement(db, departement_id)
    
    def get_productions(
        self,
        db: Session,
        departement_id:  int,
        *,
        annee: Optional[int] = None,
        produit_id: Optional[int] = None,
        limit: int = 100
    ) -> List[Any]:
        """Récupère les productions d'un département."""
        return production_repository. get_multi_filtered(
            db,
            departement_id=departement_id,
            annee=annee,
            produit_id=produit_id,
            limit=limit
        )
    
    def get_productions_stats(
        self,
        db: Session,
        departement_id: int,
        *,
        annee: Optional[int] = None
    ) -> Dict[str, Any]:
        """Récupère les statistiques de production d'un département."""
        quantite = production_repository.get_total_quantite(
            db, region_id=None, annee=annee, produit_id=None
        )
        
        count = production_repository.count_filtered(
            db, departement_id=departement_id, annee=annee
        )
        
        return {
            "departement_id": departement_id,
            "annee": annee,
            "nombre_productions": count
        }
    
    # ==========================================
    # Méthodes GeoJSON
    # ==========================================
    
    def get_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]: 
        """Récupère un département au format GeoJSON Feature."""
        result = departement_repository.get_with_geom(db, id)
        if result:
            departement = result["departement"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": departement.id,
                "nom": departement.nom,
                "code_departement": departement.code_departement,
                "region_id": departement.region_id,
                "chef_lieu": departement.chef_lieu
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            return {
                "type":  "Feature",
                "id":  departement.id,
                "properties": properties,
                "geometry": geometry
            }
        return None
    
    def get_by_region_geojson(self, db: Session, region_id: int) -> Dict[str, Any]:
        """Récupère tous les départements d'une région au format GeoJSON."""
        results = departement_repository.get_by_region_with_geom(db, region_id)
        
        features = []
        for result in results:
            departement = result["departement"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": departement.id,
                "nom": departement.nom,
                "code_departement": departement.code_departement,
                "region_id": departement. region_id,
                "chef_lieu": departement.chef_lieu
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type": "Feature",
                "id": departement.id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "features": features
        }


# Instance singleton
departement_service = DepartementService()