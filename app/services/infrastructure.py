"""
Infrastructure Service
======================
Logique métier pour les infrastructures.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
import json

from app.repositories.infrastructure import infrastructure_repository
from app. models.infrastructure import Infrastructure
from app. schemas.infrastructure import InfrastructureCreate, InfrastructureUpdate


class InfrastructureService:
    """Service pour la gestion des infrastructures."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[Infrastructure]:
        """Récupère une infrastructure par son ID."""
        return infrastructure_repository.get(db, id)
    
    def get_all(self, db: Session) -> List[Infrastructure]:
        """Récupère toutes les infrastructures."""
        return infrastructure_repository. get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[Infrastructure]:
        """Récupère une liste paginée d'infrastructures."""
        return infrastructure_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total d'infrastructures."""
        return infrastructure_repository. count(db)
    
    def create(self, db: Session, *, obj_in: InfrastructureCreate) -> Infrastructure:
        """Crée une nouvelle infrastructure."""
        return infrastructure_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: InfrastructureUpdate
    ) -> Optional[Infrastructure]:
        """Met à jour une infrastructure."""
        db_obj = infrastructure_repository. get(db, id)
        if db_obj:
            return infrastructure_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[Infrastructure]:
        """Supprime une infrastructure."""
        return infrastructure_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche et filtrage
    # ==========================================
    
    def search(
        self,
        db: Session,
        search: str,
        limit: int = 10,
        type_infrastructure:  Optional[str] = None,
        commune_id: Optional[int] = None
    ) -> List[Infrastructure]: 
        """Recherche des infrastructures par nom."""
        return infrastructure_repository.search_by_nom(
            db, search, limit, type_infrastructure, commune_id
        )
    
    def get_by_type(self, db: Session, type_infrastructure: str) -> List[Infrastructure]:
        """Récupère toutes les infrastructures d'un type donné."""
        return infrastructure_repository.get_by_type(db, type_infrastructure)
    
    def get_by_commune(self, db: Session, commune_id: int) -> List[Infrastructure]:
        """Récupère toutes les infrastructures d'une commune."""
        return infrastructure_repository.get_by_commune(db, commune_id)
    
    def get_types_disponibles(self, db: Session) -> List[str]:
        """Récupère la liste des types d'infrastructures disponibles."""
        return infrastructure_repository.get_types_disponibles(db)
    
    # ==========================================
    # Méthodes GeoJSON
    # ==========================================
    
    def get_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]: 
        """Récupère une infrastructure au format GeoJSON Feature."""
        result = infrastructure_repository.get_with_geom(db, id)
        if result:
            infrastructure = result["infrastructure"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": infrastructure.id,
                "nom": infrastructure.nom,
                "type_infrastructure": infrastructure.type_infrastructure,
                "commune_id": infrastructure.commune_id,
                "capacite": infrastructure.capacite,
                "adresse": infrastructure.adresse,
                "contact": infrastructure.contact
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            return {
                "type": "Feature",
                "id": infrastructure.id,
                "properties": properties,
                "geometry": geometry
            }
        return None
    
    def get_all_geojson(
        self,
        db: Session,
        type_infrastructure: Optional[str] = None
    ) -> Dict[str, Any]:
        """Récupère toutes les infrastructures au format GeoJSON FeatureCollection."""
        results = infrastructure_repository.get_all_with_geom(db, type_infrastructure)
        
        features = []
        for result in results:
            infrastructure = result["infrastructure"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": infrastructure.id,
                "nom": infrastructure.nom,
                "type_infrastructure": infrastructure.type_infrastructure,
                "commune_id": infrastructure.commune_id,
                "capacite":  infrastructure.capacite,
                "adresse": infrastructure.adresse,
                "contact": infrastructure.contact
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type":  "Feature",
                "id":  infrastructure.id,
                "properties": properties,
                "geometry":  geometry
            })
        
        return {
            "type": "FeatureCollection",
            "features": features
        }
    
    def get_by_commune_geojson(self, db: Session, commune_id: int) -> Dict[str, Any]:
        """Récupère toutes les infrastructures d'une commune au format GeoJSON."""
        results = infrastructure_repository.get_by_commune_with_geom(db, commune_id)
        
        features = []
        for result in results:
            infrastructure = result["infrastructure"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": infrastructure.id,
                "nom":  infrastructure.nom,
                "type_infrastructure": infrastructure.type_infrastructure,
                "commune_id":  infrastructure.commune_id,
                "capacite": infrastructure.capacite
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features. append({
                "type": "Feature",
                "id": infrastructure.id,
                "properties":  properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "features": features
        }
    
    # ==========================================
    # Méthodes statistiques
    # ==========================================
    
    def get_stats_par_type(self, db: Session) -> List[Dict[str, Any]]: 
        """Récupère les statistiques d'infrastructures par type."""
        types = self.get_types_disponibles(db)
        
        stats = []
        for type_infra in types:
            count = infrastructure_repository.count_by_type(db, type_infra)
            stats.append({
                "type_infrastructure": type_infra,
                "nombre":  count
            })
        
        return sorted(stats, key=lambda x:  x["nombre"], reverse=True)


# Instance singleton
infrastructure_service = InfrastructureService()