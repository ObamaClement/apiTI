from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class FiliereBase(BaseModel):
    """Schéma de base pour une filière."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom de la filière")
    code: str = Field(..., min_length=1, max_length=10, description="Code unique de la filière")
    description: Optional[str] = Field(None, description="Description de la filière")
    couleur: Optional[str] = Field(None, max_length=7, description="Couleur hex (ex: #FF5733)")
    icone: Optional[str] = Field(None, max_length=255, description="Nom de l'icône")


# ======================
# Schémas pour création
# ======================

class FiliereCreate(FiliereBase):
    """Schéma pour créer une filière."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class FiliereUpdate(BaseModel):
    """Schéma pour mettre à jour une filière (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    code: Optional[str] = Field(None, min_length=1, max_length=10)
    description: Optional[str] = None
    couleur: Optional[str] = Field(None, max_length=7)
    icone: Optional[str] = Field(None, max_length=255)


# ======================
# Schémas de réponse
# ======================

class FiliereResponse(FiliereBase):
    """Schéma de réponse pour une filière."""
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class FiliereListResponse(BaseModel):
    """Schéma de réponse pour une liste de filières."""
    total: int
    items: list[FiliereResponse]