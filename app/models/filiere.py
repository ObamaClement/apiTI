from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import relationship

class Filiere(Base):
    """Modèle pour la table filieres."""
    
    __tablename__ = "filieres"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True, nullable=False, index=True)
    nom = Column(String(100), nullable=False)
    description = Column(Text)
    icone = Column(String(255))
    couleur = Column(String(7))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relations (seront ajoutées après création des modèles liés)
    categories = relationship("CategorieProduit", back_populates="filiere")
    # bassins = relationship("BassinProduction", back_populates="filiere")
    
    def __repr__(self):
        return f"<Filiere(id={self.id}, nom='{self.nom}')>"