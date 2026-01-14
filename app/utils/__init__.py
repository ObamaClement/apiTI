"""
Utils Module
============
Fonctions utilitaires pour l'API. 
"""

from app.utils.pagination import (
    paginate,
    get_pagination_params,
    calculate_offset,
    calculate_total_pages,
)

from app.utils.validators import (
    validate_year,
    validate_year_range,
    validate_coordinates,
    validate_bbox,
    validate_code,
    validate_positive_number,
)

from app.utils.geojson_converter import (
    geometry_to_geojson,
    feature_to_geojson,
    features_to_collection,
    model_to_feature,
    models_to_collection,
)

__all__ = [
    # Pagination
    "paginate",
    "get_pagination_params",
    "calculate_offset",
    "calculate_total_pages",
    # Validators
    "validate_year",
    "validate_year_range",
    "validate_coordinates",
    "validate_bbox",
    "validate_code",
    "validate_positive_number",
    # GeoJSON
    "geometry_to_geojson",
    "feature_to_geojson",
    "features_to_collection",
    "model_to_feature",
    "models_to_collection",
]