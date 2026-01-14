from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class CategorieProduit(Base):
    """Modèle pour la table categories_produits."""
    
    __tablename__ = "categories_produits"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True, nullable=False, index=True)
    nom = Column(String(100), nullable=False)
    filiere_id = Column(Integer, ForeignKey("filieres.id"), nullable=False, index=True)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relations (seront ajoutées après création de tous les modèles)
    # filiere = relationship("Filiere", back_populates="categories")
    # produits = relationship("Produit", back_populates="categorie")
    
    def __repr__(self):
        return f"<CategorieProduit(id={self.id}, nom='{self.nom}')>"