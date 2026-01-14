"""
Configuration de l'application
==============================
Gestion des paramètres via variables d'environnement.
"""

import os
import pathlib
from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator
from dotenv import load_dotenv

# --- CORRECTION DU CONFLIT DE NOM ---
# On utilise pathlib.Path de manière explicite pour éviter que FastAPI
# ne le confonde avec son propre "Path" (paramètre de route).
BASE_DIR = pathlib.Path(__file__).parent.parent.parent
ENV_PATH = BASE_DIR / ".env"

# Chargement manuel du .env pour s'assurer que les variables 
# sont disponibles pour Pydantic et le système
if ENV_PATH.exists():
    load_dotenv(dotenv_path=ENV_PATH)

class Settings(BaseSettings):
    """Paramètres de configuration de l'application."""
    
    # Configuration Pydantic
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"  
    )
    
    # Informations projet
    PROJECT_NAME: str = "Cameroun WebMapping API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Environnement
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # Serveur
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # --- CONFIGURATION BASE DE DONNÉES ---
    # Priorité à l'URL complète (utilisée par Render)
    DATABASE_URL: Optional[str] = None
    
    # Paramètres individuels (utilisés en local si DATABASE_URL est absente)
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = ""
    POSTGRES_DB: str = "cameroun_agricole"
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["*"]

    @property
    def db_url(self) -> str:
        """
        Retourne l'URL de connexion à la base de données.
        Gère automatiquement les exigences SSL de Render.
        """
        url = self.DATABASE_URL
        
        if url:
            # Correction pour SQLAlchemy : 'postgres://' doit être 'postgresql://'
            if url.startswith("postgres://"):
                url = url.replace("postgres://", "postgresql://", 1)
            
            # Ajout automatique de sslmode=require pour les bases Render
            if "render.com" in url and "sslmode" not in url:
                separator = "&" if "?" in url else "?"
                url = f"{url}{separator}sslmode=require"
            
            return url

        # Construction de l'URL pour le développement local
        return (
            f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )
    
    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v):
        """Parse les origines CORS depuis une chaîne ou une liste."""
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, list):
            return v
        return ["*"]

# Instance globale des paramètres
settings = Settings()