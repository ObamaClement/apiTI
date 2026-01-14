from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ======================
# Schémas de base
# ======================

class BassinProductionBase(BaseModel):
    """Schéma de base pour un bassin de production."""
    nom: str = Field(..., min_length=1, max_length=100, description="Nom du bassin")
    code: str = Field(... , min_length=1, max_length=10, description="Code unique du bassin")
    filiere_id: int = Field(... , description="ID de la filière parente")
    description: Optional[str] = Field(None, description="Description du bassin")
    produits_dominants: Optional[List[str]] = Field(None, description="Liste des produits dominants")
    importance: Optional[str] = Field(None, max_length=50, description="Niveau d'importance (haute, moyenne, faible)")


# ======================
# Schémas pour création
# ======================

class BassinProductionCreate(BassinProductionBase):
    """Schéma pour créer un bassin de production."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class BassinProductionUpdate(BaseModel):
    """Schéma pour mettre à jour un bassin de production (tous les champs optionnels)."""
    nom: Optional[str] = Field(None, min_length=1, max_length=100)
    code: Optional[str] = Field(None, min_length=1, max_length=10)
    filiere_id: Optional[int] = None
    description: Optional[str] = None
    produits_dominants: Optional[List[str]] = None
    importance: Optional[str] = Field(None, max_length=50)


# ======================
# Schémas de réponse
# ======================

class BassinProductionResponse(BassinProductionBase):
    """Schéma de réponse pour un bassin de production."""
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class BassinProductionListResponse(BaseModel):
    """Schéma de réponse pour une liste de bassins de production."""
    total: int
    items:  list[BassinProductionResponse]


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


class BassinProductionWithFiliere(BassinProductionResponse):
    """Schéma de réponse avec la filière parente."""
    filiere: Optional[FiliereSimple] = None


# ======================
# Schémas avec géométrie
# ======================

class BassinProductionWithGeom(BassinProductionResponse):
    """Schéma de réponse avec géométrie GeoJSON."""
    geom: Optional[dict] = Field(None, description="Géométrie au format GeoJSON")