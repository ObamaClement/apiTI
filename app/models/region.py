from sqlalchemy import Column, Integer, String, Numeric, DateTime
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.core.database import Base


class Region(Base):
    """Modèle pour la table regions."""
    
    __tablename__ = "regions"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    code_region = Column(String(10), unique=True, nullable=False, index=True)
    nom = Column(String(100), nullable=False)
    chef_lieu = Column(String(100))
    superficie_km2 = Column(Numeric)
    population = Column(Integer)
    geom = Column(Geometry("MULTIPOLYGON", srid=4326))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relations (seront ajoutées après création des modèles liés)
    # departements = relationship("Departement", back_populates="region")
    # productions = relationship("Production", back_populates="region")
    
    def __repr__(self):
        return f"<Region(id={self.id}, nom='{self.nom}')>"