from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class ProduitBase(BaseModel):
    """Schéma de base pour un produit."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom du produit")
    code:  str = Field(..., min_length=1, max_length=10, description="Code unique du produit")
    categorie_id: int = Field(... , description="ID de la catégorie parente")
    nom_scientifique: Optional[str] = Field(None, max_length=150, description="Nom scientifique")
    unite_mesure: Optional[str] = Field(None, max_length=20, description="Unité de mesure (kg, tonne, etc.)")
    description: Optional[str] = Field(None, description="Description du produit")
    icone: Optional[str] = Field(None, max_length=255, description="Nom de l'icône")
    couleur: Optional[str] = Field(None, max_length=7, description="Couleur hex (ex: #FF5733)")


# ======================
# Schémas pour création
# ======================

class ProduitCreate(ProduitBase):
    """Schéma pour créer un produit."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class ProduitUpdate(BaseModel):
    """Schéma pour mettre à jour un produit (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    code: Optional[str] = Field(None, min_length=1, max_length=10)
    categorie_id: Optional[int] = None
    nom_scientifique: Optional[str] = Field(None, max_length=150)
    unite_mesure: Optional[str] = Field(None, max_length=20)
    description: Optional[str] = None
    icone: Optional[str] = Field(None, max_length=255)
    couleur: Optional[str] = Field(None, max_length=7)


# ======================
# Schémas de réponse
# ======================

class ProduitResponse(ProduitBase):
    """Schéma de réponse pour un produit."""
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ProduitListResponse(BaseModel):
    """Schéma de réponse pour une liste de produits."""
    total: int
    items:  list[ProduitResponse]


# ======================
# Schémas avec relations
# ======================

class CategorieSimple(BaseModel):
    """Schéma simplifié pour une catégorie (utilisé dans les relations)."""
    id: int
    nom: str
    code: str

    class Config: 
        from_attributes = True


class ProduitWithCategorie(ProduitResponse):
    """Schéma de réponse avec la catégorie parente."""
    categorie: Optional[CategorieSimple] = None