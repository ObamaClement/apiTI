from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class Produit(Base):
    """Modèle pour la table produits."""
    
    __tablename__ = "produits"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True, nullable=False, index=True)
    nom = Column(String(100), nullable=False)
    nom_scientifique = Column(String(150))
    categorie_id = Column(Integer, ForeignKey("categories_produits.id"), nullable=False, index=True)
    unite_mesure = Column(String(20))
    description = Column(Text)
    icone = Column(String(255))
    couleur = Column(String(7))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relations (seront ajoutées après création de tous les modèles)
    # categorie = relationship("CategorieProduit", back_populates="produits")
    # productions = relationship("Production", back_populates="produit")
    # bassins = relationship("BassinProduction", back_populates="produit")
    
    def __repr__(self):
        return f"<Produit(id={self.id}, nom='{self.nom}')>"