from pydantic import BaseModel, Field
from typing import Optional


# ======================
# Schémas de base
# ======================

class BassinCommuneBase(BaseModel):
    """Schéma de base pour une liaison bassin-commune."""
    bassin_id: int = Field(..., description="ID du bassin de production")
    commune_id: int = Field(..., description="ID de la commune")
    role: Optional[str] = Field(None, max_length=50, description="Rôle de la commune dans le bassin")


# ======================
# Schémas pour création
# ======================

class BassinCommuneCreate(BassinCommuneBase):
    """Schéma pour créer une liaison bassin-commune."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class BassinCommuneUpdate(BaseModel):
    """Schéma pour mettre à jour une liaison bassin-commune."""
    role: Optional[str] = Field(None, max_length=50)


# ======================
# Schémas de réponse
# ======================

class BassinCommuneResponse(BassinCommuneBase):
    """Schéma de réponse pour une liaison bassin-commune."""

    class Config:
        from_attributes = True


class BassinCommuneListResponse(BaseModel):
    """Schéma de réponse pour une liste de liaisons bassin-commune."""
    total: int
    items: list[BassinCommuneResponse]


# ======================
# Schémas avec relations
# ======================

class BassinSimple(BaseModel):
    """Schéma simplifié pour un bassin."""
    id: int
    nom: str
    code: str

    class Config:
        from_attributes = True


class CommuneSimple(BaseModel):
    """Schéma simplifié pour une commune."""
    id: int
    nom: str
    code_commune: str

    class Config: 
        from_attributes = True


class BassinCommuneWithRelations(BassinCommuneResponse):
    """Schéma de réponse avec les relations."""
    bassin: Optional[BassinSimple] = None
    commune: Optional[CommuneSimple] = None