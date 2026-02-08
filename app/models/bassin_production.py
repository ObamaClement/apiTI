from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, ARRAY
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.core.database import Base
#from sqlalchemy.orm import relationship

class BassinProduction(Base):
    """Modèle pour la table bassins_production."""
    
    __tablename__ = "bassins_production"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    code = Column(String(10), unique=True, nullable=False, index=True)
    filiere_id = Column(Integer, ForeignKey("filieres.id"), nullable=False, index=True)
    description = Column(Text)
    produits_dominants = Column(ARRAY(String))
    geom = Column(Geometry("MULTIPOLYGON", srid=4326))
    importance = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relations (seront ajoutées après création de tous les modèles)
   # filiere = relationship("Filiere", back_populates="bassins")
    
    def __repr__(self):
        return f"<BassinProduction(id={self.id}, nom='{self.nom}')>"