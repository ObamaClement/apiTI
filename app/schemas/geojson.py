from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any, Union, Literal


# ======================
# Types de géométrie GeoJSON
# ======================

class PointGeometry(BaseModel):
    """Géométrie Point GeoJSON."""
    type:  Literal["Point"] = "Point"
    coordinates: List[float] = Field(... , description="[longitude, latitude]")


class MultiPointGeometry(BaseModel):
    """Géométrie MultiPoint GeoJSON."""
    type: Literal["MultiPoint"] = "MultiPoint"
    coordinates: List[List[float]] = Field(... , description="Liste de [longitude, latitude]")


class LineStringGeometry(BaseModel):
    """Géométrie LineString GeoJSON."""
    type: Literal["LineString"] = "LineString"
    coordinates: List[List[float]] = Field(... , description="Liste de [longitude, latitude]")


class MultiLineStringGeometry(BaseModel):
    """Géométrie MultiLineString GeoJSON."""
    type: Literal["MultiLineString"] = "MultiLineString"
    coordinates: List[List[List[float]]]


class PolygonGeometry(BaseModel):
    """Géométrie Polygon GeoJSON."""
    type: Literal["Polygon"] = "Polygon"
    coordinates: List[List[List[float]]] = Field(..., description="Liste d'anneaux de coordonnées")


class MultiPolygonGeometry(BaseModel):
    """Géométrie MultiPolygon GeoJSON."""
    type: Literal["MultiPolygon"] = "MultiPolygon"
    coordinates: List[List[List[List[float]]]]


# Union de tous les types de géométrie
Geometry = Union[
    PointGeometry,
    MultiPointGeometry,
    LineStringGeometry,
    MultiLineStringGeometry,
    PolygonGeometry,
    MultiPolygonGeometry
]


# ======================
# Feature GeoJSON
# ======================

class Feature(BaseModel):
    """Feature GeoJSON."""
    type: Literal["Feature"] = "Feature"
    geometry: Optional[Dict[str, Any]] = Field(None, description="Géométrie GeoJSON")
    properties: Dict[str, Any] = Field(default_factory=dict, description="Propriétés de la feature")
    id: Optional[Union[str, int]] = Field(None, description="Identifiant de la feature")


class FeatureCollection(BaseModel):
    """FeatureCollection GeoJSON."""
    type: Literal["FeatureCollection"] = "FeatureCollection"
    features: List[Feature] = Field(default_factory=list, description="Liste des features")
    bbox: Optional[List[float]] = Field(None, description="Bounding box [minX, minY, maxX, maxY]")


# ======================
# Schémas de réponse GeoJSON spécifiques
# ======================

class RegionGeoJSON(Feature):
    """Feature GeoJSON pour une région."""
    pass


class DepartementGeoJSON(Feature):
    """Feature GeoJSON pour un département."""
    pass


class CommuneGeoJSON(Feature):
    """Feature GeoJSON pour une commune."""
    pass


class InfrastructureGeoJSON(Feature):
    """Feature GeoJSON pour une infrastructure."""
    pass


class BassinProductionGeoJSON(Feature):
    """Feature GeoJSON pour un bassin de production."""
    pass


class ZoneHalieutiqueGeoJSON(Feature):
    """Feature GeoJSON pour une zone halieutique."""
    pass


# ======================
# FeatureCollections spécifiques
# ======================

class RegionsFeatureCollection(FeatureCollection):
    """FeatureCollection de régions."""
    pass


class DepartementsFeatureCollection(FeatureCollection):
    """FeatureCollection de départements."""
    pass


class CommunesFeatureCollection(FeatureCollection):
    """FeatureCollection de communes."""
    pass


class InfrastructuresFeatureCollection(FeatureCollection):
    """FeatureCollection d'infrastructures."""
    pass


# ======================
# Schémas pour requêtes géospatiales
# ======================

class BoundingBox(BaseModel):
    """Bounding box pour requêtes géospatiales."""
    min_lon: float = Field(..., ge=-180, le=180, description="Longitude minimale")
    min_lat: float = Field(..., ge=-90, le=90, description="Latitude minimale")
    max_lon: float = Field(..., ge=-180, le=180, description="Longitude maximale")
    max_lat: float = Field(... , ge=-90, le=90, description="Latitude maximale")


class PointQuery(BaseModel):
    """Point pour requêtes géospatiales."""
    longitude: float = Field(..., ge=-180, le=180, description="Longitude")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude")
    rayon_km: Optional[float] = Field(None, ge=0, description="Rayon de recherche en km")