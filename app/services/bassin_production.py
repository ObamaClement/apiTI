"""
Bassin Production Service
=========================
Logique métier pour les bassins de production.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy. orm import Session
import json

from app.repositories.bassin_production import bassin_production_repository
from app.models.bassin_production import BassinProduction
from app.schemas.bassin_production import BassinProductionCreate, BassinProductionUpdate


class BassinProductionService:
    """Service pour la gestion des bassins de production."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[BassinProduction]:
        """Récupère un bassin par son ID."""
        return bassin_production_repository. get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[BassinProduction]:
        """Récupère un bassin par son code."""
        return bassin_production_repository.get_by_code(db, code)
    
    def get_all(self, db: Session) -> List[BassinProduction]:
        """Récupère tous les bassins."""
        return bassin_production_repository.get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[BassinProduction]:
        """Récupère une liste paginée de bassins."""
        return bassin_production_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db:  Session) -> int:
        """Compte le nombre total de bassins."""
        return bassin_production_repository.count(db)
    
    def create(self, db: Session, *, obj_in: BassinProductionCreate) -> BassinProduction:
        """Crée un nouveau bassin."""
        return bassin_production_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id:  int,
        obj_in:  BassinProductionUpdate
    ) -> Optional[BassinProduction]: 
        """Met à jour un bassin."""
        db_obj = bassin_production_repository.get(db, id)
        if db_obj:
            return bassin_production_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[BassinProduction]:
        """Supprime un bassin."""
        return bassin_production_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche et filtrage
    # ==========================================
    
    def search(self, db: Session, search: str, limit: int = 10) -> List[BassinProduction]: 
        """Recherche des bassins par nom."""
        return bassin_production_repository.search_by_nom(db, search, limit)
    
    def get_by_filiere(self, db: Session, filiere_id: int) -> List[BassinProduction]: 
        """Récupère tous les bassins d'une filière."""
        return bassin_production_repository.get_by_filiere(db, filiere_id)
    
    # ==========================================
    # Méthodes GeoJSON
    # ==========================================
    
    def get_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]: 
        """Récupère un bassin au format GeoJSON Feature."""
        result = bassin_production_repository.get_with_geom(db, id)
        if result:
            bassin = result["bassin"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": bassin.id,
                "nom": bassin.nom,
                "code": bassin.code,
                "filiere_id": bassin.filiere_id,
                "description": bassin.description,
                "importance": bassin.importance
            }
            
            geometry = json. loads(geojson_str) if geojson_str else None
            
            return {
                "type": "Feature",
                "id": bassin.id,
                "properties": properties,
                "geometry": geometry
            }
        return None
    
    def get_by_filiere_geojson(self, db: Session, filiere_id: int) -> Dict[str, Any]:
        """Récupère tous les bassins d'une filière au format GeoJSON."""
        results = bassin_production_repository.get_by_filiere_with_geom(db, filiere_id)
        
        features = []
        for result in results:
            bassin = result["bassin"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": bassin.id,
                "nom": bassin.nom,
                "code": bassin.code,
                "filiere_id":  bassin.filiere_id,
                "description": bassin. description,
                "importance": bassin.importance
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type": "Feature",
                "id": bassin.id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "features": features
        }
    
    def get_all_geojson(self, db: Session) -> Dict[str, Any]: 
        """Récupère tous les bassins au format GeoJSON FeatureCollection."""
        bassins = self.get_all(db)
        
        features = []
        for bassin in bassins: 
            result = bassin_production_repository. get_with_geom(db, bassin.id)
            if result:
                geojson_str = result["geojson"]
                
                properties = {
                    "id":  bassin.id,
                    "nom": bassin.nom,
                    "code": bassin.code,
                    "filiere_id": bassin.filiere_id,
                    "description": bassin.description,
                    "importance": bassin. importance
                }
                
                geometry = json.loads(geojson_str) if geojson_str else None
                
                features.append({
                    "type": "Feature",
                    "id": bassin.id,
                    "properties": properties,
                    "geometry": geometry
                })
        
        return {
            "type": "FeatureCollection",
            "features":  features
        }


# Instance singleton
bassin_production_service = BassinProductionService()