"""
GeoJSON Service
===============
Service transversal pour la conversion des entités en GeoJSON.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
import json

from app.repositories.region import region_repository
from app. repositories.departement import departement_repository
from app.repositories.commune import commune_repository
from app. repositories.zone_halieutique import zone_halieutique_repository
from app.repositories.bassin_production import bassin_production_repository
from app.repositories.infrastructure import infrastructure_repository


class GeoJSONService:
    """Service pour la génération de GeoJSON."""
    
    # ==========================================
    # Régions
    # ==========================================
    
    def get_regions_geojson(self, db: Session) -> Dict[str, Any]:
        """
        Récupère toutes les régions au format GeoJSON FeatureCollection.
        
        Returns:
            FeatureCollection GeoJSON
        """
        results = region_repository.get_all_with_geom(db)
        
        features = []
        for result in results:
            region = result["region"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": region.id,
                "nom": region.nom,
                "code_region": region.code_region,
                "chef_lieu": region.chef_lieu,
                "population": region.population,
                "superficie_km2": region.superficie_km2
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type":  "Feature",
                "id": region.id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type":  "FeatureCollection",
            "name": "regions",
            "features": features
        }
    
    def get_region_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]: 
        """
        Récupère une région au format GeoJSON Feature.
        
        Args:
            id: ID de la région
        
        Returns:
            Feature GeoJSON ou None
        """
        result = region_repository.get_with_geom(db, id)
        if not result:
            return None
        
        region = result["region"]
        geojson_str = result["geojson"]
        
        return {
            "type": "Feature",
            "id": region. id,
            "properties": {
                "id": region.id,
                "nom": region.nom,
                "code_region": region.code_region,
                "chef_lieu": region.chef_lieu,
                "population": region.population,
                "superficie_km2": region.superficie_km2
            },
            "geometry": json.loads(geojson_str) if geojson_str else None
        }
    
    # ==========================================
    # Départements
    # ==========================================
    
    def get_departements_geojson(
        self,
        db: Session,
        region_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Récupère les départements au format GeoJSON FeatureCollection.
        
        Args:
            region_id:  Filtrer par région (optionnel)
        
        Returns:
            FeatureCollection GeoJSON
        """
        if region_id:
            results = departement_repository.get_by_region_with_geom(db, region_id)
        else:
            # Récupérer tous les départements avec géométrie
            departements = departement_repository.get_all(db)
            results = []
            for dept in departements:
                result = departement_repository.get_with_geom(db, dept.id)
                if result:
                    results.append(result)
        
        features = []
        for result in results:
            departement = result["departement"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": departement.id,
                "nom": departement.nom,
                "code_departement": departement.code_departement,
                "region_id": departement.region_id,
                "chef_lieu": departement.chef_lieu
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features. append({
                "type": "Feature",
                "id": departement.id,
                "properties": properties,
                "geometry":  geometry
            })
        
        return {
            "type": "FeatureCollection",
            "name": "departements",
            "features": features
        }
    
    def get_departement_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]:
        """
        Récupère un département au format GeoJSON Feature.
        
        Args:
            id: ID du département
        
        Returns: 
            Feature GeoJSON ou None
        """
        result = departement_repository.get_with_geom(db, id)
        if not result:
            return None
        
        departement = result["departement"]
        geojson_str = result["geojson"]
        
        return {
            "type": "Feature",
            "id": departement.id,
            "properties":  {
                "id": departement.id,
                "nom":  departement.nom,
                "code_departement": departement. code_departement,
                "region_id": departement.region_id,
                "chef_lieu": departement.chef_lieu
            },
            "geometry":  json.loads(geojson_str) if geojson_str else None
        }
    
    # ==========================================
    # Communes
    # ==========================================
    
    def get_communes_geojson(
        self,
        db: Session,
        departement_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Récupère les communes au format GeoJSON FeatureCollection.
        
        Args:
            departement_id: Filtrer par département (optionnel)
        
        Returns:
            FeatureCollection GeoJSON
        """
        if departement_id: 
            results = commune_repository.get_by_departement_with_geom(db, departement_id)
        else:
            # Limiter le nombre pour éviter les problèmes de performance
            communes = commune_repository.get_multi(db, skip=0, limit=500)
            results = []
            for commune in communes:
                result = commune_repository.get_with_geom(db, commune. id)
                if result: 
                    results.append(result)
        
        features = []
        for result in results:
            commune = result["commune"]
            geojson_str = result["geojson"]
            
            properties = {
                "id":  commune.id,
                "nom": commune.nom,
                "code_commune": commune.code_commune,
                "departement_id": commune.departement_id,
                "type_commune": commune.type_commune,
                "population": commune.population
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type": "Feature",
                "id": commune.id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "name": "communes",
            "features": features
        }
    
    def get_commune_geojson(self, db: Session, id: int) -> Optional[Dict[str, Any]]:
        """
        Récupère une commune au format GeoJSON Feature.
        
        Args:
            id: ID de la commune
        
        Returns:
            Feature GeoJSON ou None
        """
        result = commune_repository.get_with_geom(db, id)
        if not result:
            return None
        
        commune = result["commune"]
        geojson_str = result["geojson"]
        
        return {
            "type": "Feature",
            "id": commune.id,
            "properties": {
                "id": commune.id,
                "nom": commune.nom,
                "code_commune": commune.code_commune,
                "departement_id": commune.departement_id,
                "type_commune": commune.type_commune,
                "population": commune. population
            },
            "geometry": json.loads(geojson_str) if geojson_str else None
        }
    
    # ==========================================
    # Zones halieutiques
    # ==========================================
    
    def get_zones_halieutiques_geojson(
        self,
        db: Session,
        type_zone: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Récupère les zones halieutiques au format GeoJSON FeatureCollection.
        
        Args:
            type_zone: Filtrer par type (optionnel)
        
        Returns:
            FeatureCollection GeoJSON
        """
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
                "nom": zone. nom,
                "type_zone": zone.type_zone,
                "description": zone.description
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features. append({
                "type": "Feature",
                "id": zone.id,
                "properties":  properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "name": "zones_halieutiques",
            "features": features
        }
    
    # ==========================================
    # Bassins de production
    # ==========================================
    
    def get_bassins_geojson(
        self,
        db: Session,
        filiere_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Récupère les bassins de production au format GeoJSON FeatureCollection.
        
        Args:
            filiere_id: Filtrer par filière (optionnel)
        
        Returns: 
            FeatureCollection GeoJSON
        """
        if filiere_id:
            results = bassin_production_repository.get_by_filiere_with_geom(db, filiere_id)
        else:
            bassins = bassin_production_repository.get_all(db)
            results = []
            for bassin in bassins:
                result = bassin_production_repository. get_with_geom(db, bassin.id)
                if result:
                    results. append(result)
        
        features = []
        for result in results:
            bassin = result["bassin"]
            geojson_str = result["geojson"]
            
            properties = {
                "id": bassin.id,
                "nom":  bassin.nom,
                "code":  bassin.code,
                "filiere_id": bassin.filiere_id,
                "description": bassin.description,
                "importance": bassin.importance
            }
            
            geometry = json. loads(geojson_str) if geojson_str else None
            
            features.append({
                "type": "Feature",
                "id": bassin. id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "name":  "bassins_production",
            "features": features
        }
    
    # ==========================================
    # Infrastructures
    # ==========================================
    
    def get_infrastructures_geojson(
        self,
        db: Session,
        type_infrastructure: Optional[str] = None,
        commune_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Récupère les infrastructures au format GeoJSON FeatureCollection.
        
        Args:
            type_infrastructure: Filtrer par type (optionnel)
            commune_id: Filtrer par commune (optionnel)
        
        Returns:
            FeatureCollection GeoJSON
        """
        if commune_id:
            results = infrastructure_repository.get_by_commune_with_geom(db, commune_id)
        else:
            results = infrastructure_repository.get_all_with_geom(db, type_infrastructure)
        
        features = []
        for result in results:
            infrastructure = result["infrastructure"]
            geojson_str = result["geojson"]
            
            properties = {
                "id":  infrastructure.id,
                "nom": infrastructure.nom,
                "type_infrastructure": infrastructure.type_infrastructure,
                "commune_id": infrastructure.commune_id,
                "capacite": infrastructure.capacite,
                "adresse": infrastructure.adresse,
                "contact": infrastructure.contact
            }
            
            geometry = json.loads(geojson_str) if geojson_str else None
            
            features.append({
                "type": "Feature",
                "id": infrastructure.id,
                "properties": properties,
                "geometry": geometry
            })
        
        return {
            "type": "FeatureCollection",
            "name": "infrastructures",
            "features": features
        }


# Instance singleton
geojson_service = GeoJSONService()