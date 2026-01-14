from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ======================
# Schémas de base
# ======================

class ProductionBase(BaseModel):
    """Schéma de base pour une production."""
    produit_id: int = Field(..., description="ID du produit")
    annee: int = Field(..., ge=1900, le=2100, description="Année de production")
    region_id: Optional[int] = Field(None, description="ID de la région")
    departement_id: Optional[int] = Field(None, description="ID du département")
    commune_id: Optional[int] = Field(None, description="ID de la commune")
    saison:  Optional[str] = Field(None, max_length=50, description="Saison de production")
    quantite: Optional[float] = Field(None, ge=0, description="Quantité produite")
    valeur_fcfa: Optional[float] = Field(None, ge=0, description="Valeur en FCFA")
    superficie_ha: Optional[float] = Field(None, ge=0, description="Superficie en hectares")
    rendement:  Optional[float] = Field(None, ge=0, description="Rendement")
    nombre_producteurs: Optional[int] = Field(None, ge=0, description="Nombre de producteurs")
    source_donnees:  Optional[str] = Field(None, max_length=100, description="Source des données")
    fiabilite: Optional[str] = Field(None, max_length=50, description="Niveau de fiabilité")
    notes: Optional[str] = Field(None, description="Notes additionnelles")


# ======================
# Schémas pour création
# ======================

class ProductionCreate(ProductionBase):
    """Schéma pour créer une production."""
    pass


# ======================
# Schémas pour mise à jour
# ======================

class ProductionUpdate(BaseModel):
    """Schéma pour mettre à jour une production (tous les champs optionnels)."""
    produit_id: Optional[int] = None
    annee: Optional[int] = Field(None, ge=1900, le=2100)
    region_id: Optional[int] = None
    departement_id:  Optional[int] = None
    commune_id: Optional[int] = None
    saison: Optional[str] = Field(None, max_length=50)
    quantite: Optional[float] = Field(None, ge=0)
    valeur_fcfa: Optional[float] = Field(None, ge=0)
    superficie_ha: Optional[float] = Field(None, ge=0)
    rendement: Optional[float] = Field(None, ge=0)
    nombre_producteurs: Optional[int] = Field(None, ge=0)
    source_donnees:  Optional[str] = Field(None, max_length=100)
    fiabilite: Optional[str] = Field(None, max_length=50)
    notes: Optional[str] = None


# ======================
# Schémas de réponse
# ======================

class ProductionResponse(ProductionBase):
    """Schéma de réponse pour une production."""
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config: 
        from_attributes = True


class ProductionListResponse(BaseModel):
    """Schéma de réponse pour une liste de productions."""
    total: int
    items:  list[ProductionResponse]


# ======================
# Schémas avec relations
# ======================

class ProduitSimple(BaseModel):
    """Schéma simplifié pour un produit."""
    id: int
    nom: str
    code:  str

    class Config:
        from_attributes = True


class RegionSimple(BaseModel):
    """Schéma simplifié pour une région."""
    id: int
    nom: str
    code_region: str

    class Config:
        from_attributes = True


class DepartementSimple(BaseModel):
    """Schéma simplifié pour un département."""
    id: int
    nom: str
    code_departement: str

    class Config: 
        from_attributes = True


class CommuneSimple(BaseModel):
    """Schéma simplifié pour une commune."""
    id: int
    nom: str
    code_commune:  str

    class Config:
        from_attributes = True


class ProductionWithRelations(ProductionResponse):
    """Schéma de réponse avec toutes les relations."""
    produit: Optional[ProduitSimple] = None
    region: Optional[RegionSimple] = None
    departement: Optional[DepartementSimple] = None
    commune: Optional[CommuneSimple] = None