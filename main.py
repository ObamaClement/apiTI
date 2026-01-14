"""
Cameroun WebMapping API
=======================
Point d'entrée principal de l'application FastAPI. 

API REST pour la cartographie des données agricoles, pastorales et halieutiques du Cameroun.
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import time

from app.core.config import settings
from app.core.database import engine, Base
from app.routers import api_router



print(f"DEBUG: DATABASE_URL chargée = {settings.DATABASE_URL is not None}")
print(f"DEBUG: URL utilisée = {settings.db_url}")

# Lifecycle de l'application
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Gestion du cycle de vie de l'application.
    - Startup: Initialisation de la base de données
    - Shutdown: Nettoyage des ressources
    """
    # Startup
    print("🚀 Démarrage de l'API Cameroun WebMapping...")
    print(f"📍 Environment: {settings. ENVIRONMENT}")
    print(f"🔗 Database:  {settings. POSTGRES_DB}@{settings.POSTGRES_SERVER}")
    
    # Créer les tables si elles n'existent pas (optionnel, car la DB est déjà remplie)
    # Base.metadata.create_all(bind=engine)
    
    yield
    
    # Shutdown
    print("👋 Arrêt de l'API Cameroun WebMapping...")


# Création de l'application FastAPI
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="""
## API de cartographie des données agricoles du Cameroun

Cette API permet d'accéder aux données de production agricole, pastorale et halieutique 
du Cameroun, avec support GeoJSON pour la visualisation cartographique. 

### Fonctionnalités principales

* 🗺️ **Divisions administratives** : Régions, départements, communes
* 🌾 **Filières agricoles** : Catégories et produits
* 📊 **Productions** : Données de production avec filtres multiples
* 🐟 **Zones halieutiques** : Zones de pêche
* 🏭 **Infrastructures** :  Marchés, entrepôts, etc.
* 📈 **Statistiques** : Agrégations, évolutions, classements
* 🗺️ **GeoJSON** :  Export des données géographiques

### Authentification

L'API est actuellement en accès libre (lecture seule).
    """,
    version=settings.VERSION,
    openapi_url=f"{settings. API_V1_STR}/openapi.json",
    docs_url=f"{settings.API_V1_STR}/docs",
    redoc_url=f"{settings.API_V1_STR}/redoc",
    lifespan=lifespan
)


# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Middleware pour mesurer le temps de réponse
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    """Ajoute le temps de traitement dans les headers de réponse."""
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(round(process_time * 1000, 2)) + "ms"
    return response


# Gestionnaire d'erreurs global
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Gestionnaire d'erreurs global."""
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Une erreur interne s'est produite",
            "error": str(exc) if settings.DEBUG else None
        }
    )


# Route racine
@app.get("/", tags=["Root"])
async def root():
    """
    Point d'entrée racine de l'API.
    Retourne les informations de base sur l'API.
    """
    return {
        "message": "Bienvenue sur l'API Cameroun WebMapping",
        "version": settings.VERSION,
        "documentation":  f"{settings.API_V1_STR}/docs",
        "redoc": f"{settings.API_V1_STR}/redoc"
    }


# Route de santé
@app.get("/health", tags=["Health"])
async def health_check():
    """
    Vérification de l'état de santé de l'API.
    Utilisé pour les health checks des load balancers.
    """
    return {
        "status":  "healthy",
        "environment": settings.ENVIRONMENT,
        "version": settings.VERSION
    }


# Inclusion du router principal avec le préfixe API
app.include_router(api_router, prefix=settings.API_V1_STR)


# Point d'entrée pour uvicorn
if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )