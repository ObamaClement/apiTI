from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ======================
# Schémas pour statistiques générales
# ======================

class StatistiquesGlobales(BaseModel):
    """Statistiques globales du système."""
    total_regions: int = Field(... , description="Nombre total de régions")
    total_departements: int = Field(..., description="Nombre total de départements")
    total_communes:  int = Field(..., description="Nombre total de communes")
    total_produits: int = Field(... , description="Nombre total de produits")
    total_productions: int = Field(..., description="Nombre total d'enregistrements de production")
    total_infrastructures: int = Field(..., description="Nombre total d'infrastructures")


# ======================
# Schémas pour statistiques de production
# ======================

class ProductionParAnnee(BaseModel):
    """Production agrégée par année."""
    annee: int
    quantite_totale: float
    valeur_totale_fcfa: float
    superficie_totale_ha: float
    nombre_enregistrements: int


class ProductionParRegion(BaseModel):
    """Production agrégée par région."""
    region_id: int
    region_nom: str
    quantite_totale: float
    valeur_totale_fcfa:  float
    pourcentage_national: Optional[float] = None


class ProductionParProduit(BaseModel):
    """Production agrégée par produit."""
    produit_id: int
    produit_nom:  str
    produit_code: str
    quantite_totale: float
    valeur_totale_fcfa: float
    nombre_regions: int


class ProductionParFiliere(BaseModel):
    """Production agrégée par filière."""
    filiere_id: int
    filiere_nom: str
    filiere_code: str
    quantite_totale: float
    valeur_totale_fcfa: float
    nombre_produits: int


# ======================
# Schémas pour évolution temporelle
# ======================

class EvolutionTemporelle(BaseModel):
    """Évolution d'un indicateur dans le temps."""
    annees: List[int]
    valeurs: List[float]
    unite: str = Field(..., description="Unité de mesure")
    variation_pourcentage: Optional[float] = Field(None, description="Variation sur la période")


class ComparaisonAnnuelle(BaseModel):
    """Comparaison entre deux années."""
    annee_reference: int
    annee_comparaison: int
    valeur_reference: float
    valeur_comparaison: float
    variation_absolue: float
    variation_pourcentage: float


# ======================
# Schémas pour classements
# ======================

class ClassementItem(BaseModel):
    """Item d'un classement."""
    rang: int
    id: int
    nom: str
    valeur: float
    pourcentage_total: Optional[float] = None


class ClassementResponse(BaseModel):
    """Réponse de classement."""
    titre: str
    unite: str
    total: float
    items: List[ClassementItem]


# ======================
# Schémas pour analyses géographiques
# ======================

class DensiteProduction(BaseModel):
    """Densité de production par zone géographique."""
    zone_id: int
    zone_nom:  str
    zone_type: str = Field(..., description="Type de zone (region, departement, commune)")
    superficie_km2: float
    quantite_produite: float
    densite:  float = Field(..., description="Quantité par km²")


class RepartitionGeographique(BaseModel):
    """Répartition géographique de la production."""
    zone_id: int
    zone_nom: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    quantite:  float
    valeur_fcfa:  float
    pourcentage:  float


# ======================
# Schémas pour tableaux de bord
# ======================

class TableauBordFiliere(BaseModel):
    """Tableau de bord pour une filière."""
    filiere_id: int
    filiere_nom: str
    nombre_produits: int
    nombre_categories: int
    production_totale: float
    valeur_totale_fcfa:  float
    principales_regions: List[str]
    evolution_annuelle: Optional[EvolutionTemporelle] = None


class TableauBordRegion(BaseModel):
    """Tableau de bord pour une région."""
    region_id: int
    region_nom: str
    nombre_departements: int
    nombre_communes: int
    population:  Optional[int] = None
    superficie_km2: Optional[float] = None
    production_totale: float
    valeur_totale_fcfa: float
    principaux_produits: List[str]