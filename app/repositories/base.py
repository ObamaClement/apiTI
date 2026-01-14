"""
Base Repository
===============
Classe de base pour les opérations CRUD génériques.
"""

from typing import Any, Dict, Generic, List, Optional, Type, TypeVar, Union
from sqlalchemy. orm import Session, DeclarativeBase
from sqlalchemy import asc, desc
from pydantic import BaseModel


# Types génériques
ModelType = TypeVar("ModelType", bound=DeclarativeBase)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class BaseRepository(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """
    Repository de base avec opérations CRUD.
    
    Attributs:
        model: Classe du modèle SQLAlchemy
    """
    
    def __init__(self, model: Type[ModelType]):
        """
        Initialise le repository.
        
        Args:
            model:  Classe du modèle SQLAlchemy
        """
        self. model = model
    
    def get(self, db: Session, id: int) -> Optional[ModelType]:
        """
        Récupère un élément par son ID.
        
        Args:
            db: Session de base de données
            id: ID de l'élément
        
        Returns:
            L'élément trouvé ou None
        """
        return db.query(self. model).filter(self.model.id == id).first()
    
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        order_by: Optional[str] = None,
        order_desc: bool = False
    ) -> List[ModelType]:
        """
        Récupère une liste d'éléments avec pagination.
        
        Args:
            db: Session de base de données
            skip: Nombre d'éléments à sauter
            limit: Nombre maximum d'éléments à retourner
            order_by:  Champ de tri (optionnel)
            order_desc:  Tri descendant si True
        
        Returns: 
            Liste d'éléments
        """
        query = db.query(self.model)
        
        # Appliquer le tri si spécifié
        if order_by and hasattr(self.model, order_by):
            column = getattr(self.model, order_by)
            query = query.order_by(desc(column) if order_desc else asc(column))
        
        return query.offset(skip).limit(limit).all()
    
    def get_all(self, db: Session) -> List[ModelType]:
        """
        Récupère tous les éléments.
        
        Args:
            db: Session de base de données
        
        Returns:
            Liste de tous les éléments
        """
        return db.query(self.model).all()
    
    def count(self, db:  Session) -> int:
        """
        Compte le nombre total d'éléments.
        
        Args:
            db:  Session de base de données
        
        Returns:
            Nombre d'éléments
        """
        return db.query(self. model).count()
    
    def create(self, db: Session, *, obj_in: CreateSchemaType) -> ModelType:
        """
        Crée un nouvel élément.
        
        Args:
            db: Session de base de données
            obj_in: Schéma de création
        
        Returns:
            L'élément créé
        """
        obj_in_data = obj_in.model_dump()
        db_obj = self. model(**obj_in_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def update(
        self,
        db: Session,
        *,
        db_obj: ModelType,
        obj_in: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> ModelType:
        """
        Met à jour un élément existant.
        
        Args:
            db:  Session de base de données
            db_obj: Objet à mettre à jour
            obj_in: Schéma de mise à jour ou dictionnaire
        
        Returns: 
            L'élément mis à jour
        """
        # Convertir en dictionnaire si nécessaire
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.model_dump(exclude_unset=True)
        
        # Appliquer les modifications
        for field, value in update_data.items():
            if hasattr(db_obj, field):
                setattr(db_obj, field, value)
        
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def delete(self, db: Session, *, id: int) -> Optional[ModelType]:
        """
        Supprime un élément par son ID.
        
        Args:
            db: Session de base de données
            id: ID de l'élément à supprimer
        
        Returns:
            L'élément supprimé ou None
        """
        obj = db. query(self.model).filter(self.model.id == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj
    
    def exists(self, db: Session, id:  int) -> bool:
        """
        Vérifie si un élément existe.
        
        Args:
            db: Session de base de données
            id:  ID de l'élément
        
        Returns:
            True si l'élément existe
        """
        return db.query(self.model).filter(self.model.id == id).first() is not None