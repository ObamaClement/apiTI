from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class SourceDonneesBase(BaseModel):
    """Schéma de base pour une source de données."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom de la source")
    code: str = Field(..., min_length=1, max_length=20, description="Code unique de la source")
    description: Optional[str] = Field(None, description="Description de la source")
    url: Optional[str] = Field(None, max_length=255, description="URL de la source")
    contact: Optional[str] = Field(None, max_length=100, description="Contact de la source")
    fiabilite: Optional[str] = Field(None, max_length=50, description="Niveau de fiabilité")


# ======================
# Schémas pour création
# ======================

class SourceDonneesCreate(SourceDonneesBase):
    """Schéma pour créer une source de données."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class SourceDonneesUpdate(BaseModel):
    """Schéma pour mettre à jour une source de données (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    code: Optional[str] = Field(None, min_length=1, max_length=20)
    description: Optional[str] = None
    url: Optional[str] = Field(None, max_length=255)
    contact: Optional[str] = Field(None, max_length=100)
    fiabilite: Optional[str] = Field(None, max_length=50)


# ======================
# Schémas de réponse
# ======================

class SourceDonneesResponse(SourceDonneesBase):
    """Schéma de réponse pour une source de données."""
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class SourceDonneesListResponse(BaseModel):
    """Schéma de réponse pour une liste de sources de données."""
    total: int
    items: list[SourceDonneesResponse]