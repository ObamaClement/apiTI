"""
Infrastructure Repository
=========================
Opérations de base de données pour les infrastructures.
"""

from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from geoalchemy2.functions import ST_AsGeoJSON

from app.repositories.base import BaseRepository
from app.models.infrastructure import Infrastructure
from app.schemas.infrastructure import InfrastructureCreate, InfrastructureUpdate


class InfrastructureRepository(BaseRepository[Infrastructure, InfrastructureCreate, InfrastructureUpdate]):
    """Repository pour les opérations sur les infrastructures."""
    
    def __init__(self):
        super().__init__(Infrastructure)
    
    def get_by_nom(self, db: Session, nom: str) -> Optional[Infrastructure]: 
        """
        Récupère une infrastructure par son nom. 
        
        Args:
            db: Session de base de données
            nom: Nom de l'infrastructure
        
        Returns:
            L'infrastructure trouvée ou None
        """
        return db.query(Infrastructure).filter(
            func.lower(Infrastructure.nom) == nom.lower()
        ).first()
    
    def get_by_type(self, db:  Session, type_infrastructure: str) -> List[Infrastructure]:
        """
        Récupère toutes les infrastructures d'un type donné.
        
        Args:
            db: Session de base de données
            type_infrastructure: Type d'infrastructure
        
        Returns:
            Liste des infrastructures du type spécifié
        """
        return db.query(Infrastructure).filter(
            Infrastructure.type_infrastructure == type_infrastructure
        ).order_by(Infrastructure.nom).all()
    
    def get_by_commune(self, db: Session, commune_id: int) -> List[Infrastructure]:
        """
        Récupère toutes les infrastructures d'une commune.
        
        Args:
            db: Session de base de données
            commune_id: ID de la commune
        
        Returns:
            Liste des infrastructures de la commune
        """
        return db.query(Infrastructure).filter(
            Infrastructure.commune_id == commune_id
        ).order_by(Infrastructure.nom).all()
    
    def search_by_nom(
        self,
        db: Session,
        search: str,
        limit: int = 10,
        type_infrastructure: Optional[str] = None,
        commune_id: Optional[int] = None
    ) -> List[Infrastructure]: 
        """
        Recherche des infrastructures par nom partiel. 
        
        Args:
            db: Session de base de données
            search: Terme de recherche
            limit: Nombre maximum de résultats
            type_infrastructure:  Filtrer par type (optionnel)
            commune_id:  Filtrer par commune (optionnel)
        
        Returns: 
            Liste des infrastructures correspondantes
        """
        query = db.query(Infrastructure).filter(
            Infrastructure.nom.ilike(f"%{search}%")
        )
        
        if type_infrastructure is not None:
            query = query.filter(
                Infrastructure.type_infrastructure == type_infrastructure
            )
        
        if commune_id is not None:
            query = query.filter(Infrastructure.commune_id == commune_id)
        
        return query.limit(limit).all()
    
    def get_with_geom(self, db:  Session, id: int) -> Optional[dict]:
        """
        Récupère une infrastructure avec sa géométrie en GeoJSON. 
        
        Args:
            db: Session de base de données
            id: ID de l'infrastructure
        
        Returns:
            Dictionnaire avec l'infrastructure et sa géométrie GeoJSON
        """
        result = db. query(
            Infrastructure,
            ST_AsGeoJSON(Infrastructure.geom).label("geojson")
        ).filter(Infrastructure.id == id).first()
        
        if result:
            infrastructure, geojson = result
            return {
                "infrastructure":  infrastructure,
                "geojson": geojson
            }
        return None
    
    def get_all_with_geom(
        self,
        db: Session,
        type_infrastructure: Optional[str] = None
    ) -> List[dict]:
        """
        Récupère toutes les infrastructures avec leurs géométries.
        
        Args:
            db: Session de base de données
            type_infrastructure:  Filtrer par type (optionnel)
        
        Returns: 
            Liste de dictionnaires avec infrastructures et géométries
        """
        query = db.query(
            Infrastructure,
            ST_AsGeoJSON(Infrastructure.geom).label("geojson")
        )
        
        if type_infrastructure is not None:
            query = query.filter(
                Infrastructure. type_infrastructure == type_infrastructure
            )
        
        results = query.all()
        
        return [
            {"infrastructure": infra, "geojson": geojson}
            for infra, geojson in results
        ]
    
    def get_by_commune_with_geom(self, db: Session, commune_id: int) -> List[dict]:
        """
        Récupère toutes les infrastructures d'une commune avec leurs géométries.
        
        Args:
            db: Session de base de données
            commune_id:  ID de la commune
        
        Returns:
            Liste de dictionnaires avec infrastructures et géométries
        """
        results = db.query(
            Infrastructure,
            ST_AsGeoJSON(Infrastructure.geom).label("geojson")
        ).filter(Infrastructure.commune_id == commune_id).all()
        
        return [
            {"infrastructure": infra, "geojson": geojson}
            for infra, geojson in results
        ]
    
    def count_by_type(self, db: Session, type_infrastructure: str) -> int:
        """
        Compte le nombre d'infrastructures d'un type. 
        
        Args:
            db: Session de base de données
            type_infrastructure: Type d'infrastructure
        
        Returns: 
            Nombre d'infrastructures
        """
        return db.query(Infrastructure).filter(
            Infrastructure.type_infrastructure == type_infrastructure
        ).count()
    
    def count_by_commune(self, db: Session, commune_id: int) -> int:
        """
        Compte le nombre d'infrastructures dans une commune.
        
        Args:
            db: Session de base de données
            commune_id:  ID de la commune
        
        Returns:
            Nombre d'infrastructures
        """
        return db.query(Infrastructure).filter(
            Infrastructure.commune_id == commune_id
        ).count()
    
    def get_types_disponibles(self, db: Session) -> List[str]:
        """
        Récupère la liste des types d'infrastructures distincts.
        
        Args:
            db: Session de base de données
        
        Returns: 
            Liste des types d'infrastructures
        """
        results = db.query(Infrastructure.type_infrastructure).distinct().all()
        return [r[0] for r in results if r[0] is not None]


# Instance singleton
infrastructure_repository = InfrastructureRepository()