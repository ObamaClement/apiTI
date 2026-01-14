"""
Commune Service
===============
Logique métier pour les communes.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy. orm import Session
import json

from app.repositories.commune import commune_repository
from app.repositories.infrastructure import infrastructure_repository
from app. repositories.production import production_repository
from app. models.commune import Commune
from app.schemas.commune import CommuneCreate, CommuneUpdate


class CommuneService:
    """Service pour la gestion des communes."""
    
    # ==========================================
    # Méthodes CRUD de base
    # ==========================================
    
    def get(self, db: Session, id: int) -> Optional[Commune]:
        """Récupère une commune par son ID."""
        return commune_repository.get(db, id)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Commune]:
        """Récupère une commune par son code."""
        return commune_repository.get_by_code(db, code)
    
    def get_all(self, db: Session) -> List[Commune]:
        """Récupère toutes les communes."""
        return commune_repository.get_all(db)
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100
    ) -> List[Commune]:
        """Récupère une liste paginée de communes."""
        return commune_repository.get_multi(db, skip=skip, limit=limit)
    
    def count(self, db: Session) -> int:
        """Compte le nombre total de communes."""
        return commune_repository.count(db)
    
    def create(self, db:  Session, *, obj_in:  CommuneCreate) -> Commune:
        """Crée une nouvelle commune."""
        return commune_repository.create(db, obj_in=obj_in)
    
    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: CommuneUpdate
    ) -> Optional[Commune]:
        """Met à jour une commune."""
        db_obj = commune_repository.get(db, id)
        if db_obj:
            return commune_repository.update(db, db_obj=db_obj, obj_in=obj_in)
        return None
    
    def delete(self, db: Session, *, id: int) -> Optional[Commune]:
        """Supprime une commune."""
        return commune_repository.delete(db, id=id)
    
    # ==========================================
    # Méthodes de recherche et filtrage
    # ==========================================
    
    def search(
        self,
        db: Session,
        search: str,
        limit: int = 10,
        departement_id: Optional[int] = None
    ) -> List[Commune]:
        """Recherche des communes par nom."""
        return commune_repository.search_by_nom(db, search, limit, departement_id)
    
    def get_by_departement(self, db: Session, departement_id: int) -> List[Commune]:
        """Récupère toutes les communes d'un département."""
        return commune_repository.get_by_departement(db, departement_id)
    
    def get_by_type(self, db: Session, type_commune: str) -> List[Commune]:
        """Récupère toutes les communes d'un type donné."""
        return commune_repository.get_by_type(db, type_commune)
    
    # ==========================================
    # Méthodes avec relations
    # ==========================================
    
    def get_infrastructures(self, db: Session, commune_id: int) -> List[Any]:
        """Récupère toutes les infrastructures d'une commune."""
        return infrastructure_repository. get_by_commune(db, commune_id)
    
    def get_infrastructures_count(self, db: Session, commune_id: int) -> int:
        """Compte le nombre d'infrastructures dans une commune."""
        return infrastructure_repository.count_by_commune(db, commune_id)
    
    def get_productions(
        self,
        db: Session,
        commune_id: int,
        *,
        annee:  Optional[int] = None,
        produit_id: Optional[int] = None,
        limit: int = 100
    ) -> List[Any]:
        """Récupère les productions d'une commune."""
        return production_repository.get_multi_filtered(
            db,
            commune_id=commune_id,
            annee=annee,
            produit_id=produit_id,
            limit=limit
        )
    
    def get_productions_count(
        self,
        db: Session,
        commune_id: int,
        *,
        annee: Optional[int] = None
    ) -> int:
        """Compte le nombre de productions d'une commune."""
        return production_repository.count_filtered(
            db,
            commune_id=commune_id,
            annee=annee
        )
    
    # ==========================================
    # Méthodes GeoJSON
    # ==========================================
    
    def get_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]:
        """Récupère une commune au format GeoJSON Feature."""
        result = commune_repository.get_with_geom(db, id)
        if result:
            commune = result["commune"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": commune.id,
                "nom": commune.nom,
                "code_commune": commune.code_commune,
                "departement_id": commune.departement_id,
                "type_commune": commune.type_commune,
                "population": commune.population
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            return {
                "type": "Feature",
                "id": commune.id,
                "properties": properties,
                "geometry": geometry
            }
        return None
    
    def get_by_departement_geojson(self, db: Session, departement_id: int) -> Dict[str, Any]:
        """Récupère toutes les communes d'un département au format GeoJSON."""
        results = commune_repository.get_by_departement_with_geom(db, departement_id)
        
        features = []
        for result in results: 
            commune = result["commune"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": commune.id,
                "nom": commune.nom,
                "code_commune": commune. code_commune,
                "departement_id": commune.departement_id,
                "type_commune": commune.type_commune,
                "population": commune.population
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type":  "Feature",
                "id":  commune.id,
                "properties": properties,
                "geometry":  geometry
            })
        
        return {
            "type": "FeatureCollection",
            "features": features
        }
    
    # ==========================================
    # Méthodes de résumé
    # ==========================================
    
    def get_resume(self, db: Session, commune_id: int) -> Optional[Dict[str, Any]]: 
        """Récupère un résumé complet d'une commune."""
        commune = self.get(db, commune_id)
        if not commune:
            return None
        
        return {
            "id":  commune.id,
            "nom": commune.nom,
            "code_commune": commune.code_commune,
            "departement_id": commune.departement_id,
            "type_commune":  commune.type_commune,
            "population": commune.population,
            "nombre_infrastructures": self.get_infrastructures_count(db, commune_id),
            "nombre_productions":  self.get_productions_count(db, commune_id)
        }


# Instance singleton
commune_service = CommuneService()