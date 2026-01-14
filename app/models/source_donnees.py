from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.core. database import Base


class SourceDonnees(Base):
    """Modèle pour la table sources_donnees."""
    
    __tablename__ = "sources_donnees"
    
    # Colonnes
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    type_source = Column(String(50))
    url = Column(String(255))
    annee_reference = Column(Integer)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relations (seront ajoutées après création des modèles liés)
    # productions = relationship("Production", back_populates="source")
    
    def __repr__(self):
        return f"<SourceDonnees(id={self.id}, nom='{self.nom}')>"