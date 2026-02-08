from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class CategorieProduitBase(BaseModel):
    """Schéma de base pour une catégorie de produit."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom de la catégorie")
    filiere_id: int = Field(..., description="ID de la filière parente")
    description: Optional[str] = Field(None, description="Description de la catégorie")


# ======================
# Schémas pour création
# ======================

class CategorieProduitCreate(CategorieProduitBase):
    """Schéma pour créer une catégorie de produit."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class CategorieProduitUpdate(BaseModel):
    """Schéma pour mettre à jour une catégorie de produit (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    filiere_id: Optional[int] = None
    description: Optional[str] = None


# ======================
# Schémas de réponse
# ======================

class CategorieProduitResponse(CategorieProduitBase):
    """Schéma de réponse pour une catégorie de produit."""
    id: int

    class Config:
        from_attributes = True


class CategorieProduitListResponse(BaseModel):
    """Schéma de réponse pour une liste de catégories de produits."""
    total: int
    items: list[CategorieProduitResponse]


# ======================
# Schémas avec relations
# ======================

class FiliereSimple(BaseModel):
    """Schéma simplifié pour une filière (utilisé dans les relations)."""
    id: int
    nom: str
    code: str

    class Config:
        from_attributes = True


class CategorieProduitWithFiliere(CategorieProduitResponse):
    """Schéma de réponse avec la filière parente."""
    filiere: Optional[FiliereSimple] = None