"""
Departement Repository
======================
Opérations de base de données pour les départements.
"""

from typing import List, Optional
from sqlalchemy. orm import Session
from sqlalchemy import func
from geoalchemy2.functions import ST_AsGeoJSON

from app.repositories.base import BaseRepository
from app.models.departement import Departement
from app. schemas.departement import DepartementCreate, DepartementUpdate


class DepartementRepository(BaseRepository[Departement, DepartementCreate, DepartementUpdate]):
    """Repository pour les opérations sur les départements."""
    
    def __init__(self):
        super().__init__(Departement)
    
    def get_by_code(self, db:  Session, code: str) -> Optional[Departement]:
        """
        Récupère un département par son code.
        
        Args:
            db: Session de base de données
            code: Code du département
        
        Returns: 
            Le département trouvé ou None
        """
        return db.query(Departement).filter(
            Departement.code_departement == code
        ).first()
    
    def get_by_region(self, db: Session, region_id: int) -> List[Departement]:
        """
        Récupère tous les départements d'une région. 
        
        Args:
            db: Session de base de données
            region_id: ID de la région
        
        Returns: 
            Liste des départements de la région
        """
        return db. query(Departement).filter(
            Departement.region_id == region_id
        ).order_by(Departement. nom).all()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[Departement]: 
        """
        Récupère un département par son nom. 
        
        Args:
            db: Session de base de données
            nom: Nom du département
        
        Returns:
            Le département trouvé ou None
        """
        return db.query(Departement).filter(
            func.lower(Departement. nom) == nom.lower()
        ).first()
    
    def search_by_nom(self, db: Session, search: str, limit: int = 10) -> List[Departement]:
        """
        Recherche des départements par nom partiel.
        
        Args:
            db: Session de base de données
            search:  Terme de recherche
            limit: Nombre maximum de résultats
        
        Returns:
            Liste des départements correspondants
        """
        return db.query(Departement).filter(
            Departement.nom.ilike(f"%{search}%")
        ).limit(limit).all()
    
    def get_with_geom(self, db: Session, id: int) -> Optional[dict]:
        """
        Récupère un département avec sa géométrie en GeoJSON.
        
        Args:
            db: Session de base de données
            id: ID du département
        
        Returns:
            Dictionnaire avec le département et sa géométrie GeoJSON
        """
        result = db.query(
            Departement,
            ST_AsGeoJSON(Departement.geom).label("geojson")
        ).filter(Departement.id == id).first()
        
        if result:
            departement, geojson = result
            return {
                "departement": departement,
                "geojson": geojson
            }
        return None
    
    def get_by_region_with_geom(self, db: Session, region_id:  int) -> List[dict]:
        """
        Récupère tous les départements d'une région avec leurs géométries.
        
        Args:
            db:  Session de base de données
            region_id: ID de la région
        
        Returns:
            Liste de dictionnaires avec départements et géométries
        """
        results = db.query(
            Departement,
            ST_AsGeoJSON(Departement.geom).label("geojson")
        ).filter(Departement.region_id == region_id).all()
        
        return [
            {"departement": dept, "geojson": geojson}
            for dept, geojson in results
        ]
    
    def count_by_region(self, db: Session, region_id: int) -> int:
        """
        Compte le nombre de départements dans une région.
        
        Args:
            db: Session de base de données
            region_id:  ID de la région
        
        Returns:
            Nombre de départements
        """
        return db.query(Departement).filter(
            Departement.region_id == region_id
        ).count()


# Instance singleton
departement_repository = DepartementRepository()