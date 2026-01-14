from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class CommuneBase(BaseModel):
    """Schéma de base pour une commune."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom de la commune")
    code_commune: str = Field(..., min_length=1, max_length=10, description="Code unique de la commune")
    departement_id: int = Field(... , description="ID du département parent")
    type_commune: Optional[str] = Field(None, max_length=50, description="Type de commune (urbaine, rurale)")
    population: Optional[int] = Field(None, ge=0, description="Population totale")
    superficie_km2: Optional[float] = Field(None, ge=0, description="Superficie en km²")


# ======================
# Schémas pour création
# ======================

class CommuneCreate(CommuneBase):
    """Schéma pour créer une commune."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class CommuneUpdate(BaseModel):
    """Schéma pour mettre à jour une commune (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    code_commune: Optional[str] = Field(None, min_length=1, max_length=10)
    departement_id: Optional[int] = None
    type_commune: Optional[str] = Field(None, max_length=50)
    population: Optional[int] = Field(None, ge=0)
    superficie_km2: Optional[float] = Field(None, ge=0)


# ======================
# Schémas de réponse
# ======================

class CommuneResponse(CommuneBase):
    """Schéma de réponse pour une commune."""
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CommuneListResponse(BaseModel):
    """Schéma de réponse pour une liste de communes."""
    total: int
    items:  list[CommuneResponse]


# ======================
# Schémas avec relations
# ======================

class DepartementSimple(BaseModel):
    """Schéma simplifié pour un département (utilisé dans les relations)."""
    id: int
    nom:  str
    code_departement: str

    class Config:
        from_attributes = True


class CommuneWithDepartement(CommuneResponse):
    """Schéma de réponse avec le département parent."""
    departement: Optional[DepartementSimple] = None


# ======================
# Schémas avec géométrie
# ======================

class CommuneWithGeom(CommuneResponse):
    """Schéma de réponse avec géométrie GeoJSON."""
    geom: Optional[dict] = Field(None, description="Géométrie au format GeoJSON")