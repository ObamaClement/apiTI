from sqlalchemy import Column, Integer, String, Numeric, DateTime, ARRAY
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.core.database import Base


class ZoneHalieutique(Base):
    """Modèle pour la table zones_halieutiques."""
    
    __tablename__ = "zones_halieutiques"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    type_zone = Column(String(50))
    superficie_km2 = Column(Numeric)
    geom = Column(Geometry("MULTIPOLYGON", srid=4326))
    departements_concernes = Column(ARRAY(String))
    especes_principales = Column(ARRAY(String))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<ZoneHalieutique(id={self.id}, nom='{self.nom}')>"