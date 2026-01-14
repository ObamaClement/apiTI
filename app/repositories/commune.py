"""
Commune Repository
==================
Opérations de base de données pour les communes.
"""

from typing import List, Optional
from sqlalchemy. orm import Session
from sqlalchemy import func
from geoalchemy2.functions import ST_AsGeoJSON

from app.repositories.base import BaseRepository
from app.models.commune import Commune
from app.schemas. commune import CommuneCreate, CommuneUpdate


class CommuneRepository(BaseRepository[Commune, CommuneCreate, CommuneUpdate]):
    """Repository pour les opérations sur les communes."""
    
    def __init__(self):
        super().__init__(Commune)
    
    def get_by_code(self, db: Session, code: str) -> Optional[Commune]:
        """
        Récupère une commune par son code.
        
        Args:
            db: Session de base de données
            code: Code de la commune
        
        Returns: 
            La commune trouvée ou None
        """
        return db. query(Commune).filter(
            Commune.code_commune == code
        ).first()
    
    def get_by_departement(self, db: Session, departement_id: int) -> List[Commune]:
        """
        Récupère toutes les communes d'un département.
        
        Args:
            db: Session de base de données
            departement_id: ID du département
        
        Returns:
            Liste des communes du département
        """
        return db.query(Commune).filter(
            Commune.departement_id == departement_id
        ).order_by(Commune.nom).all()
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[Commune]:
        """
        Récupère une commune par son nom. 
        
        Args:
            db: Session de base de données
            nom: Nom de la commune
        
        Returns:
            La commune trouvée ou None
        """
        return db.query(Commune).filter(
            func. lower(Commune.nom) == nom.lower()
        ).first()
    
    def search_by_nom(
        self, 
        db: Session, 
        search: str, 
        limit: int = 10,
        departement_id: Optional[int] = None
    ) -> List[Commune]:
        """
        Recherche des communes par nom partiel.
        
        Args:
            db: Session de base de données
            search: Terme de recherche
            limit: Nombre maximum de résultats
            departement_id:  Filtrer par département (optionnel)
        
        Returns:
            Liste des communes correspondantes
        """
        query = db.query(Commune).filter(
            Commune.nom.ilike(f"%{search}%")
        )
        
        if departement_id is not None:
            query = query.filter(Commune.departement_id == departement_id)
        
        return query.limit(limit).all()
    
    def get_by_type(self, db: Session, type_commune: str) -> List[Commune]:
        """
        Récupère toutes les communes d'un type donné.
        
        Args:
            db: Session de base de données
            type_commune: Type de commune (urbaine, rurale)
        
        Returns:
            Liste des communes du type spécifié
        """
        return db.query(Commune).filter(
            Commune.type_commune == type_commune
        ).order_by(Commune.nom).all()
    
    def get_with_geom(self, db:  Session, id: int) -> Optional[dict]:
        """
        Récupère une commune avec sa géométrie en GeoJSON. 
        
        Args:
            db: Session de base de données
            id: ID de la commune
        
        Returns:
            Dictionnaire avec la commune et sa géométrie GeoJSON
        """
        result = db.query(
            Commune,
            ST_AsGeoJSON(Commune.geom).label("geojson")
        ).filter(Commune.id == id).first()
        
        if result: 
            commune, geojson = result
            return {
                "commune": commune,
                "geojson": geojson
            }
        return None
    
    def get_by_departement_with_geom(self, db: Session, departement_id: int) -> List[dict]:
        """
        Récupère toutes les communes d'un département avec leurs géométries. 
        
        Args:
            db: Session de base de données
            departement_id: ID du département
        
        Returns: 
            Liste de dictionnaires avec communes et géométries
        """
        results = db.query(
            Commune,
            ST_AsGeoJSON(Commune. geom).label("geojson")
        ).filter(Commune.departement_id == departement_id).all()
        
        return [
            {"commune":  commune, "geojson": geojson}
            for commune, geojson in results
        ]
    
    def count_by_departement(self, db:  Session, departement_id: int) -> int:
        """
        Compte le nombre de communes dans un département.
        
        Args:
            db: Session de base de données
            departement_id: ID du département
        
        Returns:
            Nombre de communes
        """
        return db. query(Commune).filter(
            Commune.departement_id == departement_id
        ).count()
    
    def get_population_totale_departement(self, db: Session, departement_id: int) -> int:
        """
        Calcule la population totale des communes d'un département.
        
        Args:
            db:  Session de base de données
            departement_id: ID du département
        
        Returns:
            Population totale
        """
        result = db.query(func.sum(Commune.population)).filter(
            Commune.departement_id == departement_id
        ).scalar()
        return result or 0


# Instance singleton
commune_repository = CommuneRepository()