"""
Zone Halieutique Service
========================
Logique métier pour les zones halieutiques.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy. orm import Session
import json

from app.repositories. zone_halieutique import zone_halieutique_repository
from app.models.zone_halieutique import ZoneHalieutique
from app.schemas.zone_halieutique import ZoneHalieutiqueCreate, ZoneHalieutiqueUpdate


class ZoneHalieutiqueService:
    """Service pour la gestion des zones halieutiques."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[ZoneHalieutique]:
        """Récupère une zone par son ID."""
        return zone_halieutique_repository.get(db, id)
    
    def get_all(self, db: Session) -> List[ZoneHalieutique]:
        """Récupère toutes les zones."""
        return zone_halieutique_repository.get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[ZoneHalieutique]: 
        """Récupère une liste paginée de zones."""
        return zone_halieutique_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de zones."""
        return zone_halieutique_repository.count(db)
    
    def create(self, db: Session, *, obj_in: ZoneHalieutiqueCreate) -> ZoneHalieutique: 
        """Crée une nouvelle zone."""
        return zone_halieutique_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: ZoneHalieutiqueUpdate
    ) -> Optional[ZoneHalieutique]:
        """Met à jour une zone."""
        db_obj = zone_halieutique_repository.get(db, id)
        if db_obj:
            return zone_halieutique_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id:  int) -> Optional[ZoneHalieutique]:
        """Supprime une zone."""
        return zone_halieutique_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche et filtrage
    # ==========================================
    
    def search(self, db: Session, search: str, limit: int = 10) -> List[ZoneHalieutique]:
        """Recherche des zones par nom."""
        return zone_halieutique_repository.search_by_nom(db, search, limit)
    
    def get_by_type(self, db: Session, type_zone:  str) -> List[ZoneHalieutique]:
        """Récupère toutes les zones d'un type donné."""
        return zone_halieutique_repository.get_by_type(db, type_zone)
    
    def get_types_disponibles(self, db: Session) -> List[str]:
        """Récupère la liste des types de zones disponibles."""
        return zone_halieutique_repository.get_types_disponibles(db)
    
    # ==========================================
    # Méthodes GeoJSON
    # ==========================================
    
    def get_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]: 
        """Récupère une zone au format GeoJSON Feature."""
        result = zone_halieutique_repository.get_with_geom(db, id)
        if result:
            zone = result["zone"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": zone. id,
                "nom": zone.nom,
                "type_zone": zone.type_zone,
                "description": zone.description
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            return {
                "type": "Feature",
                "id": zone.id,
                "properties": properties,
                "geometry": geometry
            }
        return None
    
    def get_all_geojson(self, db: Session, type_zone: Optional[str] = None) -> Dict[str, Any]:
        """Récupère toutes les zones au format GeoJSON FeatureCollection."""
        results = zone_halieutique_repository.get_all_with_geom(db)
        
        features = []
        for result in results:
            zone = result["zone"]
            geojson_str = result["geojson"]
            
            # Filtrer par type si spécifié
            if type_zone and zone.type_zone != type_zone:
                continue
            
            properties = {
                "id": zone.id,
                "nom": zone.nom,
                "type_zone": zone. type_zone,
                "description": zone.description
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type": "Feature",
                "id": zone.id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "features": features
        }


# Instance singleton
zone_halieutique_service = ZoneHalieutiqueService()