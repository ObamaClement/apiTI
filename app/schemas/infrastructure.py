from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class InfrastructureBase(BaseModel):
    """Schéma de base pour une infrastructure."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom de l'infrastructure")
    type_infrastructure: Optional[str] = Field(None, max_length=50, description="Type d'infrastructure")
    commune_id: Optional[int] = Field(None, description="ID de la commune")
    capacite: Optional[str] = Field(None, max_length=100, description="Capacité de l'infrastructure")
    adresse: Optional[str] = Field(None, description="Adresse de l'infrastructure")
    contact: Optional[str] = Field(None, max_length=100, description="Contact de l'infrastructure")


# ======================
# Schémas pour création
# ======================

class InfrastructureCreate(InfrastructureBase):
    """Schéma pour créer une infrastructure."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class InfrastructureUpdate(BaseModel):
    """Schéma pour mettre à jour une infrastructure (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    type_infrastructure:  Optional[str] = Field(None, max_length=50)
    commune_id: Optional[int] = None
    capacite: Optional[str] = Field(None, max_length=100)
    adresse: Optional[str] = None
    contact: Optional[str] = Field(None, max_length=100)


# ======================
# Schémas de réponse
# ======================

class InfrastructureResponse(InfrastructureBase):
    """Schéma de réponse pour une infrastructure."""
    id: int
    created_at: Optional[datetime] = None

    class Config: 
        from_attributes = True


class InfrastructureListResponse(BaseModel):
    """Schéma de réponse pour une liste d'infrastructures."""
    total: int
    items:  list[InfrastructureResponse]


# ======================
# Schémas avec relations
# ======================

class CommuneSimple(BaseModel):
    """Schéma simplifié pour une commune (utilisé dans les relations)."""
    id: int
    nom: str
    code_commune: str

    class Config: 
        from_attributes = True


class InfrastructureWithCommune(InfrastructureResponse):
    """Schéma de réponse avec la commune parente."""
    commune: Optional[CommuneSimple] = None


# ======================
# Schémas avec géométrie
# ======================

class InfrastructureWithGeom(InfrastructureResponse):
    """Schéma de réponse avec géométrie GeoJSON."""
    geom: Optional[dict] = Field(None, description="Géométrie au format GeoJSON (Point)")