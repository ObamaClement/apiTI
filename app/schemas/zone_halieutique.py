from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ======================
# Schémas de base
# ======================

class ZoneHalieutiqueBase(BaseModel):
    """Schéma de base pour une zone halieutique."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom de la zone")
    type_zone: Optional[str] = Field(None, max_length=50, description="Type de zone (maritime, fluviale, lacustre)")
    superficie_km2: Optional[float] = Field(None, ge=0, description="Superficie en km²")
    departements_concernes: Optional[List[str]] = Field(None, description="Liste des départements concernés")
    especes_principales: Optional[List[str]] = Field(None, description="Liste des espèces principales")


# ======================
# Schémas pour création
# ======================

class ZoneHalieutiqueCreate(ZoneHalieutiqueBase):
    """Schéma pour créer une zone halieutique."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class ZoneHalieutiqueUpdate(BaseModel):
    """Schéma pour mettre à jour une zone halieutique (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    type_zone: Optional[str] = Field(None, max_length=50)
    superficie_km2: Optional[float] = Field(None, ge=0)
    departements_concernes: Optional[List[str]] = None
    especes_principales: Optional[List[str]] = None


# ======================
# Schémas de réponse
# ======================

class ZoneHalieutiqueResponse(ZoneHalieutiqueBase):
    """Schéma de réponse pour une zone halieutique."""
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ZoneHalieutiqueListResponse(BaseModel):
    """Schéma de réponse pour une liste de zones halieutiques."""
    total: int
    items: list[ZoneHalieutiqueResponse]


# ======================
# Schémas avec géométrie
# ======================

class ZoneHalieutiqueWithGeom(ZoneHalieutiqueResponse):
    """Schéma de réponse avec géométrie GeoJSON."""
    geom: Optional[dict] = Field(None, description="Géométrie au format GeoJSON")