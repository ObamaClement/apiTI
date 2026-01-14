"""
Pagination Utilities
====================
Fonctions pour gérer la pagination des résultats.
"""

from typing import TypeVar, Generic, List, Optional
from pydantic import BaseModel
from sqlalchemy. orm import Query


T = TypeVar("T")


class PaginationParams(BaseModel):
    """Paramètres de pagination."""
    page: int = 1
    limit: int = 20
    
    @property
    def offset(self) -> int:
        """Calcule l'offset pour la requête SQL."""
        return (self.page - 1) * self.limit


class PaginatedResult(BaseModel, Generic[T]):
    """Résultat paginé générique."""
    items: List[T]
    total: int
    page: int
    limit: int
    total_pages: int
    has_next: bool
    has_prev: bool


def get_pagination_params(
    page: int = 1,
    limit: int = 20,
    max_limit: int = 100
) -> PaginationParams: 
    """
    Récupère et valide les paramètres de pagination.
    
    Args:
        page:  Numéro de page (1-indexed)
        limit: Nombre d'éléments par page
        max_limit: Limite maximale autorisée
    
    Returns:
        PaginationParams validés
    """
    # Validation page
    if page < 1:
        page = 1
    
    # Validation limit
    if limit < 1:
        limit = 20
    if limit > max_limit:
        limit = max_limit
    
    return PaginationParams(page=page, limit=limit)


def paginate(
    query: Query,
    page: int = 1,
    limit: int = 20
) -> dict:
    """
    Applique la pagination à une requête SQLAlchemy.
    
    Args:
        query: Requête SQLAlchemy
        page: Numéro de page (1-indexed)
        limit: Nombre d'éléments par page
    
    Returns: 
        Dict avec items, total, et métadonnées de pagination
    """
    # Compte total
    total = query.count()
    
    # Calcul des pages
    total_pages = (total + limit - 1) // limit if total > 0 else 1
    
    # Validation page
    if page < 1:
        page = 1
    if page > total_pages: 
        page = total_pages
    
    # Calcul offset
    offset = (page - 1) * limit
    
    # Récupération des items
    items = query.offset(offset).limit(limit).all()
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1
    }


def calculate_offset(page: int, limit: int) -> int:
    """
    Calcule l'offset pour une page donnée.
    
    Args:
        page: Numéro de page (1-indexed)
        limit: Nombre d'éléments par page
    
    Returns:
        Offset pour la requête SQL
    """
    return (max(1, page) - 1) * limit


def calculate_total_pages(total: int, limit: int) -> int:
    """
    Calcule le nombre total de pages. 
    
    Args:
        total: Nombre total d'éléments
        limit: Nombre d'éléments par page
    
    Returns:
        Nombre total de pages
    """
    if total <= 0:
        return 1
    return (total + limit - 1) // limit