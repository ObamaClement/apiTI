"""
Zone Halieutique Repository
===========================
Opérations de base de données pour les zones halieutiques.
"""

from typing import List, Optional
from sqlalchemy. orm import Session
from sqlalchemy import func
from geoalchemy2.functions import ST_AsGeoJSON

from app.repositories.base import BaseRepository
from app.models.zone_halieutique import ZoneHalieutique
from app.schemas.zone_halieutique import ZoneHalieutiqueCreate, ZoneHalieutiqueUpdate


class ZoneHalieutiqueRepository(BaseRepository[ZoneHalieutique, ZoneHalieutiqueCreate, ZoneHalieutiqueUpdate]):
    """Repository pour les opérations sur les zones halieutiques."""
    
    def __init__(self):
        super().__init__(ZoneHalieutique)
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[ZoneHalieutique]:
        """
        Récupère une zone par son nom.
        
        Args:
            db: Session de base de données
            nom: Nom de la zone
        
        Returns:
            La zone trouvée ou None
        """
        return db.query(ZoneHalieutique).filter(
            func.lower(ZoneHalieutique.nom) == nom.lower()
        ).first()
    
    def get_by_type(self, db: Session, type_zone: str) -> List[ZoneHalieutique]:
        """
        Récupère toutes les zones d'un type donné.
        
        Args:
            db: Session de base de données
            type_zone: Type de zone (maritime, fluviale, lacustre)
        
        Returns:
            Liste des zones du type spécifié
        """
        return db.query(ZoneHalieutique).filter(
            ZoneHalieutique.type_zone == type_zone
        ).order_by(ZoneHalieutique.nom).all()
    
    def search_by_nom(self, db: Session, search: str, limit: int = 10) -> List[ZoneHalieutique]: 
        """
        Recherche des zones par nom partiel. 
        
        Args:
            db: Session de base de données
            search: Terme de recherche
            limit: Nombre maximum de résultats
        
        Returns: 
            Liste des zones correspondantes
        """
        return db.query(ZoneHalieutique).filter(
            ZoneHalieutique.nom.ilike(f"%{search}%")
        ).limit(limit).all()
    
    def get_with_geom(self, db:  Session, id: int) -> Optional[dict]:
        """
        Récupère une zone avec sa géométrie en GeoJSON. 
        
        Args:
            db: Session de base de données
            id: ID de la zone
        
        Returns:
            Dictionnaire avec la zone et sa géométrie GeoJSON
        """
        result = db.query(
            ZoneHalieutique,
            ST_AsGeoJSON(ZoneHalieutique.geom).label("geojson")
        ).filter(ZoneHalieutique.id == id).first()
        
        if result:
            zone, geojson = result
            return {
                "zone": zone,
                "geojson": geojson
            }
        return None
    
    def get_all_with_geom(self, db:  Session) -> List[dict]:
        """
        Récupère toutes les zones avec leurs géométries.
        
        Args:
            db: Session de base de données
        
        Returns: 
            Liste de dictionnaires avec zones et géométries
        """
        results = db.query(
            ZoneHalieutique,
            ST_AsGeoJSON(ZoneHalieutique. geom).label("geojson")
        ).all()
        
        return [
            {"zone": zone, "geojson": geojson}
            for zone, geojson in results
        ]
    
    def get_types_disponibles(self, db: Session) -> List[str]:
        """
        Récupère la liste des types de zones distincts.
        
        Args:
            db: Session de base de données
        
        Returns: 
            Liste des types de zones
        """
        results = db.query(ZoneHalieutique.type_zone).distinct().all()
        return [r[0] for r in results if r[0] is not None]


# Instance singleton
zone_halieutique_repository = ZoneHalieutiqueRepository()