from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class DepartementBase(BaseModel):
    """Schéma de base pour un département."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom du département")
    code_departement: str = Field(..., min_length=1, max_length=10, description="Code unique du département")
    chef_lieu: Optional[str] = Field(None, max_length=100, description="Chef-lieu du département")
    superficie_km2: Optional[float] = Field(None, ge=0, description="Superficie en km²")
    population: Optional[int] = Field(None, ge=0, description="Population totale")
    region_id: int = Field(..., description="ID de la région parente")


# ======================
# Schémas pour création
# ======================

class DepartementCreate(DepartementBase):
    """Schéma pour créer un département."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class DepartementUpdate(BaseModel):
    """Schéma pour mettre à jour un département (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    code_departement: Optional[str] = Field(None, min_length=1, max_length=10)
    chef_lieu: Optional[str] = Field(None, max_length=100)
    superficie_km2: Optional[float] = Field(None, ge=0)
    population: Optional[int] = Field(None, ge=0)
    region_id: Optional[int] = None


# ======================
# Schémas de réponse
# ======================

class DepartementResponse(DepartementBase):
    """Schéma de réponse pour un département."""
    id: int
    created_at:  Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config: 
        from_attributes = True


class DepartementListResponse(BaseModel):
    """Schéma de réponse pour une liste de départements."""
    total: int
    items: list[DepartementResponse]


# ======================
# Schémas avec relations
# ======================

class RegionSimple(BaseModel):
    """Schéma simplifié pour une région (utilisé dans les relations)."""
    id: int
    nom: str
    code_region: str

    class Config:
        from_attributes = True


class DepartementWithRegion(DepartementResponse):
    """Schéma de réponse avec la région parente."""
    region: Optional[RegionSimple] = None


# ======================
# Schémas avec géométrie
# ======================

class DepartementWithGeom(DepartementResponse):
    """Schéma de réponse avec géométrie GeoJSON."""
    geom: Optional[dict] = Field(None, description="Géométrie au format GeoJSON")