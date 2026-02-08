from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base


class CategorieProduit(Base):
    """Modèle pour la table categories_produits."""
    
    __tablename__ = "categories_produits"
    
    # Colonnes — le 1er argument est le nom réel en BDD
    id = Column("id_categorie", Integer, primary_key=True, index=True)
    nom = Column("nom_categorie", String(100), nullable=False)
    filiere_id = Column("id_filiere", Integer, ForeignKey("filieres.id"), nullable=False, index=True)
    description = Column(Text)
    
    # Relations
    filiere = relationship("Filiere", back_populates="categories")
    produits = relationship("Produit", back_populates="categorie")
    
    def __repr__(self):
        return f"<CategorieProduit(id={self.id}, nom='{self.nom}')>"