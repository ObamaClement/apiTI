from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class RegionBase(BaseModel):
    """Schéma de base pour une région."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom de la région")
    code_region: str = Field(..., min_length=1, max_length=10, description="Code unique de la région")
    chef_lieu: Optional[str] = Field(None, max_length=100, description="Chef-lieu de la région")
    superficie_km2: Optional[float] = Field(None, ge=0, description="Superficie en km²")
    population: Optional[int] = Field(None, ge=0, description="Population totale")


# ======================
# Schémas pour création
# ======================

class RegionCreate(RegionBase):
    """Schéma pour créer une région."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class RegionUpdate(BaseModel):
    """Schéma pour mettre à jour une région (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    code_region: Optional[str] = Field(None, min_length=1, max_length=10)
    chef_lieu: Optional[str] = Field(None, max_length=100)
    superficie_km2: Optional[float] = Field(None, ge=0)
    population: Optional[int] = Field(None, ge=0)


# ======================
# Schémas de réponse
# ======================

class RegionResponse(RegionBase):
    """Schéma de réponse pour une région."""
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class RegionListResponse(BaseModel):
    """Schéma de réponse pour une liste de régions."""
    total: int
    items: list[RegionResponse]


# ======================
# Schémas avec géométrie
# ======================

class RegionWithGeom(RegionResponse):
    """Schéma de réponse avec géométrie GeoJSON."""
    geom: Optional[dict] = Field(None, description="Géométrie au format GeoJSON")