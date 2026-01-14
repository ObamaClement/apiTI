"""
GeoJSON Converter Utilities
===========================
Fonctions pour convertir les géométries PostGIS en GeoJSON.
"""

from typing import Any, Dict, List, Optional, Union
import json
from geoalchemy2 import WKBElement
from geoalchemy2.shape import to_shape
from shapely.geometry import mapping


def geometry_to_geojson(geom: Optional[WKBElement]) -> Optional[Dict[str, Any]]:
    """
    Convertit une géométrie PostGIS (WKBElement) en GeoJSON.
    
    Args:
        geom: Géométrie PostGIS (WKBElement)
    
    Returns:
        Dictionnaire GeoJSON ou None si pas de géométrie
    """
    if geom is None: 
        return None
    
    try:
        # Convertir WKBElement en shape Shapely
        shape = to_shape(geom)
        # Convertir shape en dictionnaire GeoJSON
        return mapping(shape)
    except Exception: 
        return None


def feature_to_geojson(
    properties: Dict[str, Any],
    geom:  Optional[WKBElement] = None,
    feature_id: Optional[Union[int, str]] = None
) -> Dict[str, Any]:
    """
    Crée une Feature GeoJSON à partir de propriétés et d'une géométrie.
    
    Args:
        properties: Propriétés de la feature
        geom:  Géométrie PostGIS (optionnel)
        feature_id: ID de la feature (optionnel)
    
    Returns:
        Feature GeoJSON
    """
    feature = {
        "type":  "Feature",
        "properties":  properties,
        "geometry": geometry_to_geojson(geom)
    }
    
    if feature_id is not None:
        feature["id"] = feature_id
    
    return feature


def features_to_collection(
    features: List[Dict[str, Any]],
    bbox: Optional[List[float]] = None
) -> Dict[str, Any]:
    """
    Crée une FeatureCollection GeoJSON à partir d'une liste de features.
    
    Args:
        features:  Liste de features GeoJSON
        bbox: Bounding box optionnelle [minX, minY, maxX, maxY]
    
    Returns: 
        FeatureCollection GeoJSON
    """
    collection = {
        "type": "FeatureCollection",
        "features": features
    }
    
    if bbox is not None: 
        collection["bbox"] = bbox
    
    return collection


def model_to_feature(
    model: Any,
    properties_fields: List[str],
    geom_field: str = "geom",
    id_field: str = "id"
) -> Dict[str, Any]:
    """
    Convertit un modèle SQLAlchemy en Feature GeoJSON.
    
    Args:
        model: Instance du modèle SQLAlchemy
        properties_fields: Liste des champs à inclure dans properties
        geom_field:  Nom du champ géométrie
        id_field: Nom du champ ID
    
    Returns:
        Feature GeoJSON
    """
    # Extraire les propriétés
    properties = {}
    for field in properties_fields:
        value = getattr(model, field, None)
        # Convertir les types non-sérialisables
        if hasattr(value, 'isoformat'):  # datetime
            value = value.isoformat()
        properties[field] = value
    
    # Extraire la géométrie
    geom = getattr(model, geom_field, None)
    
    # Extraire l'ID
    feature_id = getattr(model, id_field, None)
    
    return feature_to_geojson(properties, geom, feature_id)


def models_to_collection(
    models: List[Any],
    properties_fields: List[str],
    geom_field: str = "geom",
    id_field: str = "id",
    bbox: Optional[List[float]] = None
) -> Dict[str, Any]:
    """
    Convertit une liste de modèles SQLAlchemy en FeatureCollection GeoJSON.
    
    Args:
        models: Liste d'instances de modèles SQLAlchemy
        properties_fields: Liste des champs à inclure dans properties
        geom_field: Nom du champ géométrie
        id_field: Nom du champ ID
        bbox: Bounding box optionnelle
    
    Returns:
        FeatureCollection GeoJSON
    """
    features = [
        model_to_feature(model, properties_fields, geom_field, id_field)
        for model in models
    ]
    
    return features_to_collection(features, bbox)


def calculate_bbox_from_features(features: List[Dict[str, Any]]) -> Optional[List[float]]:
    """
    Calcule la bounding box à partir d'une liste de features.
    
    Args:
        features:  Liste de features GeoJSON
    
    Returns:
        Bounding box [minX, minY, maxX, maxY] ou None
    """
    if not features: 
        return None
    
    min_x = float('inf')
    min_y = float('inf')
    max_x = float('-inf')
    max_y = float('-inf')
    
    for feature in features:
        geom = feature.get("geometry")
        if geom is None:
            continue
        
        coords = extract_coordinates(geom)
        for x, y in coords:
            min_x = min(min_x, x)
            min_y = min(min_y, y)
            max_x = max(max_x, x)
            max_y = max(max_y, y)
    
    if min_x == float('inf'):
        return None
    
    return [min_x, min_y, max_x, max_y]


def extract_coordinates(geometry: Dict[str, Any]) -> List[tuple]:
    """
    Extrait toutes les coordonnées d'une géométrie GeoJSON.
    
    Args:
        geometry: Géométrie GeoJSON
    
    Returns:
        Liste de tuples (x, y)
    """
    coords = []
    geom_type = geometry.get("type")
    coordinates = geometry.get("coordinates", [])
    
    if geom_type == "Point":
        coords. append((coordinates[0], coordinates[1]))
    
    elif geom_type == "MultiPoint" or geom_type == "LineString":
        for coord in coordinates:
            coords.append((coord[0], coord[1]))
    
    elif geom_type == "MultiLineString" or geom_type == "Polygon":
        for ring in coordinates:
            for coord in ring:
                coords.append((coord[0], coord[1]))
    
    elif geom_type == "MultiPolygon": 
        for polygon in coordinates: 
            for ring in polygon:
                for coord in ring:
                    coords.append((coord[0], coord[1]))
    
    return coords