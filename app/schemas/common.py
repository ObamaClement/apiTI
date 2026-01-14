from pydantic import BaseModel, Field
from typing import Optional, List, Any, Generic, TypeVar
from datetime import datetime
from enum import Enum


# ======================
# Type générique pour pagination
# ======================

T = TypeVar("T")


# ======================
# Énumérations
# ======================

class OrdreTriEnum(str, Enum):
    """Ordre de tri."""
    ASC = "asc"
    DESC = "desc"


class FormatExportEnum(str, Enum):
    """Format d'export."""
    JSON = "json"
    CSV = "csv"
    GEOJSON = "geojson"
    EXCEL = "xlsx"


# ======================
# Pagination
# ======================

class PaginationParams(BaseModel):
    """Paramètres de pagination."""
    page: int = Field(default=1, ge=1, description="Numéro de page")
    taille: int = Field(default=20, ge=1, le=100, description="Nombre d'éléments par page")
    
    @property
    def offset(self) -> int:
        return (self. page - 1) * self.taille
    
    @property
    def limit(self) -> int:
        return self.taille


class PaginationMeta(BaseModel):
    """Métadonnées de pagination."""
    page: int = Field(... , description="Page actuelle")
    taille: int = Field(..., description="Taille de la page")
    total: int = Field(..., description="Nombre total d'éléments")
    total_pages: int = Field(..., description="Nombre total de pages")
    has_next: bool = Field(... , description="Page suivante disponible")
    has_prev: bool = Field(..., description="Page précédente disponible")


class PaginatedResponse(BaseModel):
    """Réponse paginée générique."""
    items: List[Any] = Field(..., description="Liste des éléments")
    meta: PaginationMeta = Field(..., description="Métadonnées de pagination")


# ======================
# Filtres communs
# ======================

class FiltreTemporel(BaseModel):
    """Filtre temporel."""
    annee: Optional[int] = Field(None, ge=1900, le=2100, description="Année spécifique")
    annee_debut: Optional[int] = Field(None, ge=1900, le=2100, description="Année de début")
    annee_fin: Optional[int] = Field(None, ge=1900, le=2100, description="Année de fin")


class FiltreGeographique(BaseModel):
    """Filtre géographique."""
    region_id: Optional[int] = Field(None, description="ID de la région")
    departement_id: Optional[int] = Field(None, description="ID du département")
    commune_id: Optional[int] = Field(None, description="ID de la commune")


class FiltreProduction(FiltreTemporel, FiltreGeographique):
    """Filtre combiné pour les productions."""
    filiere_id: Optional[int] = Field(None, description="ID de la filière")
    categorie_id: Optional[int] = Field(None, description="ID de la catégorie")
    produit_id: Optional[int] = Field(None, description="ID du produit")
    saison:  Optional[str] = Field(None, max_length=50, description="Saison")


# ======================
# Tri
# ======================

class TriParams(BaseModel):
    """Paramètres de tri."""
    champ: str = Field(default="id", description="Champ de tri")
    ordre: OrdreTriEnum = Field(default=OrdreTriEnum.ASC, description="Ordre de tri")


# ======================
# Réponses génériques
# ======================

class MessageResponse(BaseModel):
    """Réponse avec message simple."""
    message: str = Field(..., description="Message de réponse")
    success: bool = Field(default=True, description="Succès de l'opération")


class ErrorResponse(BaseModel):
    """Réponse d'erreur."""
    error: str = Field(..., description="Message d'erreur")
    code: str = Field(... , description="Code d'erreur")
    details: Optional[Any] = Field(None, description="Détails de l'erreur")


class DeleteResponse(BaseModel):
    """Réponse de suppression."""
    message: str = Field(default="Élément supprimé avec succès")
    id: int = Field(..., description="ID de l'élément supprimé")


# ======================
# Santé de l'API
# ======================

class HealthCheck(BaseModel):
    """Vérification de santé de l'API."""
    status: str = Field(default="ok", description="Statut de l'API")
    version: str = Field(... , description="Version de l'API")
    database:  str = Field(..., description="Statut de la base de données")
    timestamp: datetime = Field(default_factory=datetime.now, description="Horodatage")


class APIInfo(BaseModel):
    """Informations sur l'API."""
    nom: str = Field(..., description="Nom de l'API")
    version: str = Field(..., description="Version de l'API")
    description: str = Field(... , description="Description de l'API")
    documentation_url: str = Field(... , description="URL de la documentation")
    contact: Optional[str] = Field(None, description="Contact")