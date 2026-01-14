from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base


class BassinCommune(Base):
    """Modèle pour la table de liaison bassin_communes."""
    
    __tablename__ = "bassin_communes"
    
    # Clés primaires composées
    bassin_id = Column(Integer, ForeignKey("bassins_production.id"), primary_key=True)
    commune_id = Column(Integer, ForeignKey("communes.id"), primary_key=True)
    role = Column(String(50))
    
    def __repr__(self):
        return f"<BassinCommune(bassin_id={self.bassin_id}, commune_id={self.commune_id})>"