"""
Script de lancement de l'API. 
"""

import uvicorn
from app.core.config import settings


if __name__ == "__main__":
    print("=" * 50)
    print("  CAMEROUN WEBMAPPING API")
    print("=" * 50)
    print(f"  Environment: {settings.ENVIRONMENT}")
    print(f"  Debug: {settings.DEBUG}")
    print(f"  URL: http://localhost:8000{settings.API_V1_STR}/docs")
    print("=" * 50 + "\n")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )