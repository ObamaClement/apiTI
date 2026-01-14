"""
Bassin Production Repository
============================
Opérations de base de données pour les bassins de production.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from geoalchemy2.functions import ST_AsGeoJSON

from app.repositories.base import BaseRepository
from app.models.bassin_production import BassinProduction
from app.schemas.bassin_production import BassinProductionCreate, BassinProductionUpdate


class BassinProductionRepository(BaseRepository[BassinProduction, BassinProductionCreate, BassinProductionUpdate]):
    """Repository pour les opérations sur les bassins de production."""
    
    def __init__(self):
        super().__init__(BassinProduction)
    
    def get_by_code(self, db: Session, code: str) -> Optional[BassinProduction]: 
        """
        Récupère un bassin par son code. 
        
        Args:
            db: Session de base de données
            code: Code du bassin
        
        Returns:
            Le bassin trouvé ou None
        """
        return db.query(BassinProduction).filter(
            BassinProduction.code == code
        ).first()
    
    def get_by_filiere(self, db: Session, filiere_id: int) -> List[BassinProduction]: 
        """
        Récupère tous les bassins d'une filière.
        
        Args:
            db: Session de base de données
            filiere_id:  ID de la filière
        
        Returns:
            Liste des bassins de la filière
        """
        return db.query(BassinProduction).filter(
            BassinProduction.filiere_id == filiere_id
        ).order_by(BassinProduction.nom).all()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[BassinProduction]:
        """
        Récupère un bassin par son nom.
        
        Args:
            db: Session de base de données
            nom: Nom du bassin
        
        Returns:
            Le bassin trouvé ou None
        """
        return db.query(BassinProduction).filter(
            func. lower(BassinProduction.nom) == nom.lower()
        ).first()
    
    def search_by_nom(self, db: Session, search: str, limit: int = 10) -> List[BassinProduction]: 
        """
        Recherche des bassins par nom partiel. 
        
        Args:
            db: Session de base de données
            search: Terme de recherche
            limit: Nombre maximum de résultats
        
        Returns: 
            Liste des bassins correspondants
        """
        return db. query(BassinProduction).filter(
            BassinProduction. nom.ilike(f"%{search}%")
        ).limit(limit).all()
    
    def get_with_geom(self, db: Session, id: int) -> Optional[dict]:
        """
        Récupère un bassin avec sa géométrie en GeoJSON.
        
        Args:
            db:  Session de base de données
            id: ID du bassin
        
        Returns:
            Dictionnaire avec le bassin et sa géométrie GeoJSON
        """
        result = db.query(
            BassinProduction,
            ST_AsGeoJSON(BassinProduction.geom).label("geojson")
        ).filter(BassinProduction.id == id).first()
        
        if result:
            bassin, geojson = result
            return {
                "bassin":  bassin,
                "geojson": geojson
            }
        return None
    
    def get_by_filiere_with_geom(self, db: Session, filiere_id: int) -> List[dict]:
        """
        Récupère tous les bassins d'une filière avec leurs géométries.
        
        Args:
            db: Session de base de données
            filiere_id: ID de la filière
        
        Returns:
            Liste de dictionnaires avec bassins et géométries
        """
        results = db.query(
            BassinProduction,
            ST_AsGeoJSON(BassinProduction. geom).label("geojson")
        ).filter(BassinProduction.filiere_id == filiere_id).all()
        
        return [
            {"bassin": bassin, "geojson": geojson}
            for bassin, geojson in results
        ]
    
    def count_by_filiere(self, db: Session, filiere_id: int) -> int:
        """
        Compte le nombre de bassins dans une filière. 
        
        Args:
            db: Session de base de données
            filiere_id: ID de la filière
        
        Returns: 
            Nombre de bassins
        """
        return db.query(BassinProduction).filter(
            BassinProduction.filiere_id == filiere_id
        ).count()


# Instance singleton
bassin_production_repository = BassinProductionRepository()