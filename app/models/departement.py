from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.core.database import Base
from sqlalchemy.orm import relationship

class Departement(Base):
    """Modèle pour la table departements."""
    
    __tablename__ = "departements"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    code_departement = Column(String(10), unique=True, nullable=False, index=True)
    nom = Column(String(100), nullable=False)
    chef_lieu = Column(String(100))
    superficie_km2 = Column(Numeric)
    population = Column(Integer)
    region_id = Column(Integer, ForeignKey("regions.id"), nullable=False, index=True)
    geom = Column(Geometry("MULTIPOLYGON", srid=4326))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relations (seront ajoutées après création de tous les modèles)
    # region = relationship("Region", back_populates="departements")
    # communes = relationship("Commune", back_populates="departement")
    # productions = relationship("Production", back_populates="departement")
    
    def __repr__(self):
        return f"<Departement(id={self.id}, nom='{self.nom}')>"