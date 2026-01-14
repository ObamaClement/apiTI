"""
Validators Utilities
====================
Fonctions de validation pour les données entrantes.
"""

from typing import Optional, Tuple
from datetime import datetime
from fastapi import HTTPException, status


# Constantes pour le Cameroun
CAMEROUN_BBOX = {
    "min_lon": 8.4,
    "max_lon":  16.2,
    "min_lat":  1.6,
    "max_lat":  13.1
}

ANNEE_MIN = 1960  # Indépendance du Cameroun
ANNEE_MAX = datetime.now().year + 1


def validate_year(
    annee: int,
    annee_min: int = ANNEE_MIN,
    annee_max: int = ANNEE_MAX,
    raise_exception: bool = True
) -> bool:
    """
    Valide une année.
    
    Args:
        annee: Année à valider
        annee_min: Année minimale autorisée
        annee_max: Année maximale autorisée
        raise_exception:  Lever une exception si invalide
    
    Returns: 
        True si valide
    
    Raises:
        HTTPException:  Si l'année est invalide et raise_exception=True
    """
    if annee_min <= annee <= annee_max: 
        return True
    
    if raise_exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Année invalide:  {annee}. Doit être entre {annee_min} et {annee_max}."
        )
    return False


def validate_year_range(
    annee_debut: Optional[int] = None,
    annee_fin: Optional[int] = None,
    raise_exception: bool = True
) -> bool:
    """
    Valide une plage d'années.
    
    Args:
        annee_debut: Année de début
        annee_fin: Année de fin
        raise_exception: Lever une exception si invalide
    
    Returns:
        True si valide
    """
    if annee_debut is not None: 
        validate_year(annee_debut, raise_exception=raise_exception)
    
    if annee_fin is not None:
        validate_year(annee_fin, raise_exception=raise_exception)
    
    if annee_debut is not None and annee_fin is not None: 
        if annee_debut > annee_fin:
            if raise_exception:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Plage d'années invalide: {annee_debut} > {annee_fin}"
                )
            return False
    
    return True


def validate_coordinates(
    longitude: float,
    latitude: float,
    check_cameroun:  bool = False,
    raise_exception: bool = True
) -> bool:
    """
    Valide des coordonnées géographiques.
    
    Args:
        longitude: Longitude (-180 à 180)
        latitude: Latitude (-90 à 90)
        check_cameroun: Vérifier si les coordonnées sont au Cameroun
        raise_exception: Lever une exception si invalide
    
    Returns:
        True si valide
    """
    # Validation longitude
    if not -180 <= longitude <= 180:
        if raise_exception: 
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Longitude invalide: {longitude}. Doit être entre -180 et 180."
            )
        return False
    
    # Validation latitude
    if not -90 <= latitude <= 90:
        if raise_exception:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Latitude invalide: {latitude}.  Doit être entre -90 et 90."
            )
        return False
    
    # Vérification Cameroun
    if check_cameroun: 
        if not (CAMEROUN_BBOX["min_lon"] <= longitude <= CAMEROUN_BBOX["max_lon"] and
                CAMEROUN_BBOX["min_lat"] <= latitude <= CAMEROUN_BBOX["max_lat"]):
            if raise_exception:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Coordonnées hors du Cameroun:  ({longitude}, {latitude})"
                )
            return False
    
    return True


def validate_bbox(
    min_lon: float,
    min_lat: float,
    max_lon: float,
    max_lat: float,
    check_cameroun: bool = False,
    raise_exception: bool = True
) -> bool:
    """
    Valide une bounding box.
    
    Args:
        min_lon:  Longitude minimale
        min_lat: Latitude minimale
        max_lon: Longitude maximale
        max_lat: Latitude maximale
        check_cameroun:  Vérifier l'intersection avec le Cameroun
        raise_exception: Lever une exception si invalide
    
    Returns: 
        True si valide
    """
    # Validation des coordonnées individuelles
    validate_coordinates(min_lon, min_lat, raise_exception=raise_exception)
    validate_coordinates(max_lon, max_lat, raise_exception=raise_exception)
    
    # Vérification de la cohérence
    if min_lon > max_lon:
        if raise_exception:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Bounding box invalide: min_lon ({min_lon}) > max_lon ({max_lon})"
            )
        return False
    
    if min_lat > max_lat:
        if raise_exception:
            raise HTTPException(
                status_code=status. HTTP_400_BAD_REQUEST,
                detail=f"Bounding box invalide: min_lat ({min_lat}) > max_lat ({max_lat})"
            )
        return False
    
    # Vérification intersection Cameroun
    if check_cameroun:
        if (max_lon < CAMEROUN_BBOX["min_lon"] or 
            min_lon > CAMEROUN_BBOX["max_lon"] or
            max_lat < CAMEROUN_BBOX["min_lat"] or 
            min_lat > CAMEROUN_BBOX["max_lat"]):
            if raise_exception:
                raise HTTPException(
                    status_code=status. HTTP_400_BAD_REQUEST,
                    detail="Bounding box n'intersecte pas le Cameroun"
                )
            return False
    
    return True


def validate_code(
    code: str,
    min_length: int = 1,
    max_length: int = 10,
    raise_exception: bool = True
) -> bool:
    """
    Valide un code (région, département, etc.).
    
    Args:
        code: Code à valider
        min_length: Longueur minimale
        max_length: Longueur maximale
        raise_exception: Lever une exception si invalide
    
    Returns:
        True si valide
    """
    if not code or len(code. strip()) < min_length:
        if raise_exception: 
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Code trop court: minimum {min_length} caractères"
            )
        return False
    
    if len(code) > max_length:
        if raise_exception:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Code trop long: maximum {max_length} caractères"
            )
        return False
    
    return True


def validate_positive_number(
    value: float,
    field_name: str = "valeur",
    allow_zero: bool = True,
    raise_exception: bool = True
) -> bool:
    """
    Valide un nombre positif.
    
    Args:
        value: Valeur à valider
        field_name: Nom du champ pour le message d'erreur
        allow_zero: Autoriser zéro
        raise_exception:  Lever une exception si invalide
    
    Returns:
        True si valide
    """
    if allow_zero: 
        if value < 0:
            if raise_exception:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"{field_name} doit être >= 0"
                )
            return False
    else:
        if value <= 0:
            if raise_exception: 
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"{field_name} doit être > 0"
                )
            return False
    
    return True