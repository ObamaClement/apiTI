"""
Region Repository
=================
Opérations de base de données pour les régions.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from geoalchemy2.functions import ST_AsGeoJSON

from app.repositories.base import BaseRepository
from app.models.region import Region
from app.schemas.region import RegionCreate, RegionUpdate


class RegionRepository(BaseRepository[Region, RegionCreate, RegionUpdate]):
    """Repository pour les opérations sur les régions."""
    
    def __init__(self):
        super().__init__(Region)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Region]:
        """
        Récupère une région par son code.
        
        Args:
            db: Session de base de données
            code: Code de la région
        
        Returns:
            La région trouvée ou None
        """
        return db.query(Region).filter(Region.code_region == code).first()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[Region]: 
        """
        Récupère une région par son nom (insensible à la casse).
        
        Args:
            db: Session de base de données
            nom: Nom de la région
        
        Returns:
            La région trouvée ou None
        """
        return db.query(Region).filter(func.lower(Region.nom) == nom.lower()).first()
    
    def search_by_nom(self, db:  Session, search:  str, limit: int = 10) -> List[Region]:
        """
        Recherche des régions par nom partiel.
        
        Args:
            db: Session de base de données
            search: Terme de recherche
            limit:  Nombre maximum de résultats
        
        Returns:
            Liste des régions correspondantes
        """
        return db.query(Region).filter(
            Region.nom.ilike(f"%{search}%")
        ).limit(limit).all()
    
    def get_with_geom(self, db: Session, id: int) -> Optional[dict]:
        """
        Récupère une région avec sa géométrie en GeoJSON.
        
        Args:
            db: Session de base de données
            id: ID de la région
        
        Returns:
            Dictionnaire avec la région et sa géométrie GeoJSON
        """
        result = db.query(
            Region,
            ST_AsGeoJSON(Region.geom).label("geojson")
        ).filter(Region.id == id).first()
        
        if result:
            region, geojson = result
            return {
                "region": region,
                "geojson": geojson
            }
        return None
    
    def get_all_with_geom(self, db: Session) -> List[dict]:
        """
        Récupère toutes les régions avec leurs géométries en GeoJSON.
        
        Args:
            db: Session de base de données
        
        Returns:
            Liste de dictionnaires avec régions et géométries
        """
        results = db.query(
            Region,
            ST_AsGeoJSON(Region.geom).label("geojson")
        ).all()
        
        return [
            {"region": region, "geojson": geojson}
            for region, geojson in results
        ]
    
    def get_population_totale(self, db: Session) -> int:
        """
        Calcule la population totale de toutes les régions.
        
        Args:
            db:  Session de base de données
        
        Returns:
            Population totale
        """
        result = db.query(func.sum(Region.population)).scalar()
        return result or 0
    
    def get_superficie_totale(self, db:  Session) -> float:
        """
        Calcule la superficie totale de toutes les régions.
        
        Args:
            db: Session de base de données
        
        Returns:
            Superficie totale en km²
        """
        result = db.query(func.sum(Region.superficie_km2)).scalar()
        return result or 0.0


# Instance singleton
region_repository = RegionRepository()