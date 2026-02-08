from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.core.database import Base
from sqlalchemy.orm import relationship

class Infrastructure(Base):
    """Modèle pour la table infrastructures."""
    
    __tablename__ = "infrastructures"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    type_infrastructure = Column(String(50))
    commune_id = Column(Integer, ForeignKey("communes.id"), index=True)
    capacite = Column(String(100))
    geom = Column(Geometry("POINT", srid=4326))
    adresse = Column(Text)
    contact = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relations (seront ajoutées après)
    #commune = relationship("Commune", back_populates="infrastructures")
    
    def __repr__(self):
        return f"<Infrastructure(id={self.id}, nom='{self.nom}')>"