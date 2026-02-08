from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.core.database import Base
from sqlalchemy.orm import relationship

class Commune(Base):
    """Modèle pour la table communes."""
    
    __tablename__ = "communes"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    code_commune = Column(String(10), unique=True, nullable=False, index=True)
    nom = Column(String(100), nullable=False)
    type_commune = Column(String(50))
    population = Column(Integer)
    departement_id = Column(Integer, ForeignKey("departements.id"), nullable=False, index=True)
    geom = Column(Geometry("MULTIPOLYGON", srid=4326))
    centroid = Column(Geometry("POINT", srid=4326))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relations (seront ajoutées après création de tous les modèles)
    # departement = relationship("Departement", back_populates="communes")
    # bassins = relationship("BassinProduction", back_populates="commune")
    # productions = relationship("Production", back_populates="commune")
    
    def __repr__(self):
        return f"<Commune(id={self.id}, nom='{self.nom}')>"