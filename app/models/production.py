from sqlalchemy import Column, Integer, String, Numeric, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import relationship

class Production(Base):
    """Modèle pour la table productions."""
    
    __tablename__ = "productions"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    produit_id = Column(Integer, ForeignKey("produits.id"), nullable=False, index=True)
    commune_id = Column(Integer, ForeignKey("communes.id"), index=True)
    departement_id = Column(Integer, ForeignKey("departements.id"), index=True)
    region_id = Column(Integer, ForeignKey("regions.id"), index=True)
    annee = Column(Integer, nullable=False, index=True)
    saison = Column(String(50))
    quantite = Column(Numeric)
    valeur_fcfa = Column(Numeric)
    superficie_ha = Column(Numeric)
    rendement = Column(Numeric)
    nombre_producteurs = Column(Integer)
    source_donnees = Column(String(100))
    fiabilite = Column(String(50))
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relations (seront ajoutées après création de tous les modèles)
    produit = relationship("Produit", back_populates="productions")
    # commune = relationship("Commune", back_populates="productions")
    # departement = relationship("Departement", back_populates="productions")
    # region = relationship("Region", back_populates="productions")
    
    def __repr__(self):
        return f"<Production(id={self.id}, produit_id={self.produit_id}, annee={self.annee})>"