#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SCRIPT D'AUDIT EXHAUSTIF - API WEBMAPPING CAMEROUN
==================================================
Ce script teste les 68 endpoints de l'API.
Il génère un rapport détaillé (rapport_audit_api.txt) contenant :
- L'URL appelée
- Les paramètres envoyés
- Le code HTTP de retour
- Le corps de la réponse JSON

PRÉREQUIS :
  pip install requests
"""

import requests
import json
import time
import sys
from datetime import datetime

# =============================================================================
# 1. CONFIGURATION
# =============================================================================

CONFIG = {
    "BASE_URL": "http://localhost:8000/api/v1",
    "OUTPUT_FILE": "rapport_audit_api.txt",
    "TIMEOUT": 10,
    "HEADERS": {
        "Accept": "application/json",
        "User-Agent": "AuditScript/1.0"
    }
}

# Contexte global pour stocker les IDs récupérés dynamiquement
CONTEXT = {
    "region_id": None,
    "departement_id": None,
    "commune_id": None,
    "filiere_id": None,
    "categorie_id": None,
    "produit_id": None,
    "production_id": None,
    "bassin_id": None,
    "zone_halieutique_id": None,
    "infrastructure_id": None,
    "source_id": None
}

# =============================================================================
# 2. MOTEUR DE TEST ET DE LOGGING
# =============================================================================

def init_log_file():
    """Initialise le fichier de rapport."""
    with open(CONFIG["OUTPUT_FILE"], "w", encoding="utf-8") as f:
        f.write("="*80 + "\n")
        f.write(f" RAPPORT D'AUDIT API - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f" Base URL: {CONFIG['BASE_URL']}\n")
        f.write("="*80 + "\n\n")
    print(f"Rapport initialisé : {CONFIG['OUTPUT_FILE']}")

def log_transaction(title, method, url, params, status, response_body, duration):
    """Écrit les détails de la transaction dans le fichier."""
    with open(CONFIG["OUTPUT_FILE"], "a", encoding="utf-8") as f:
        f.write("-" * 80 + "\n")
        f.write(f"TEST: {title}\n")
        f.write("-" * 80 + "\n")
        f.write(f"REQ : {method} {url}\n")
        if params:
            f.write(f"ARGS: {json.dumps(params, ensure_ascii=False)}\n")
        
        f.write(f"RESP: Status {status} ({duration:.3f}s)\n")
        
        # Formatage du JSON pour la lisibilité
        try:
            if response_body:
                pretty_json = json.dumps(response_body, indent=2, ensure_ascii=False)
                # On tronque si c'est trop long pour ne pas polluer le rapport (ex: GeoJSON géant)
                if len(pretty_json) > 2000:
                    f.write(f"BODY: (Tronqué - Taille {len(pretty_json)} chars)\n")
                    f.write(pretty_json[:2000] + "\n... [Suite tronquée]")
                else:
                    f.write(f"BODY:\n{pretty_json}")
            else:
                f.write("BODY: <Empty>")
        except:
            f.write(f"BODY (Raw): {response_body}")
        
        f.write("\n\n")

def call_api(method, endpoint, title, params=None, extract_id_key=None, context_key=None):
    """
    Exécute l'appel API, loggue le résultat et met à jour le contexte.
    
    Args:
        method (str): GET, POST, etc.
        endpoint (str): Route (ex: /regions/)
        title (str): Description pour le rapport
        params (dict): Query params
        extract_id_key (str): Si présent, cherche cette clé dans la réponse pour update le context
        context_key (str): Clé du CONTEXT à mettre à jour
    """
    
    # Remplacement dynamique des IDs dans l'URL (ex: /regions/{region_id})
    for key, value in CONTEXT.items():
        placeholder = f"{{{key}}}"
        if placeholder in endpoint:
            if value is None:
                print(f"⚠️  SKIP: {title} (Manque ID pour {key})")
                with open(CONFIG["OUTPUT_FILE"], "a") as f:
                    f.write(f"SKIP: {title} - ID manquant pour {key}\n\n")
                return None
            endpoint = endpoint.replace(placeholder, str(value))

    url = f"{CONFIG['BASE_URL']}{endpoint}"
    
    print(f"Testing: {title}...", end=" ", flush=True)
    
    start_time = time.time()
    try:
        response = requests.request(
            method, 
            url, 
            params=params, 
            headers=CONFIG["HEADERS"], 
            timeout=CONFIG["TIMEOUT"]
        )
        duration = time.time() - start_time
        
        try:
            response_data = response.json()
        except:
            response_data = response.text

        # Logging
        log_transaction(title, method, url, params, response.status_code, response_data, duration)
        
        # Mise à jour du contexte (State)
        if response.status_code == 200 and extract_id_key and context_key and isinstance(response_data, dict):
            # Gestion des formats {total: N, items: [...]} vs [...]
            items = response_data.get("items", response_data.get("data", []))
            
            # Si la réponse est directement une liste
            if isinstance(response_data, list):
                items = response_data

            if items and len(items) > 0:
                first_item = items[0]
                if "id" in first_item:
                    CONTEXT[context_key] = first_item["id"]
                    # Cas spécifique pour le code région
                    if "code_region" in first_item and context_key == "region_id":
                        CONTEXT["region_code"] = first_item["code_region"]
        
        if response.status_code in [200, 201]:
            print("OK")
        else:
            print(f"FAIL ({response.status_code})")
            
        return response_data

    except Exception as e:
        print(f"ERROR: {e}")
        with open(CONFIG["OUTPUT_FILE"], "a") as f:
            f.write(f"EXCEPTION: {e}\n\n")
        return None

# =============================================================================
# 3. SCÉNARIOS DE TEST (68 ROUTES)
# =============================================================================

def run_audit():
    init_log_file()
    
    # --- PHASE 0: SYSTEM ---
    call_api("GET", "/health", "Health Check")

    # --- PHASE 1: SOURCES ---
    call_api("GET", "/sources/", "Liste des sources", 
             extract_id_key=True, context_key="source_id")
    call_api("GET", "/sources/{source_id}", "Détail d'une source")

    # --- PHASE 2: FILIÈRES & CATÉGORIES ---
    call_api("GET", "/filieres/", "Liste des filières", 
             extract_id_key=True, context_key="filiere_id")
    call_api("GET", "/filieres/search", "Recherche filière", params={"q": "agr"})
    call_api("GET", "/filieres/{filiere_id}", "Détail filière")
    
    # On récupère une catégorie depuis la filière
    res = call_api("GET", "/filieres/{filiere_id}/categories", "Catégories d'une filière")
    if res and isinstance(res, dict) and "items" in res and len(res["items"]) > 0:
        CONTEXT["categorie_id"] = res["items"][0]["id"]
    elif res and isinstance(res, dict) and "categories" in res and len(res["categories"]) > 0:
        CONTEXT["categorie_id"] = res["categories"][0]["id"]

    call_api("GET", "/filieres/{filiere_id}/produits", "Produits d'une filière")
    
    call_api("GET", "/categories/", "Liste des catégories (Global)")
    call_api("GET", "/categories/{categorie_id}", "Détail catégorie")
    call_api("GET", "/categories/{categorie_id}/produits", "Produits d'une catégorie")

    # --- PHASE 3: DIVISIONS ADMINISTRATIVES ---
    call_api("GET", "/regions/", "Liste des régions", 
             extract_id_key=True, context_key="region_id")
    call_api("GET", "/regions/search", "Recherche région", params={"q": "No"})
    call_api("GET", "/regions/{region_id}", "Détail région")
    
    # On récupère un département depuis la région
    res = call_api("GET", "/regions/{region_id}/departements", "Départements d'une région")
    # Logique d'extraction spécifique si l'API retourne une liste ou un wrapper
    items = []
    if isinstance(res, dict): items = res.get("items", res.get("departements", []))
    elif isinstance(res, list): items = res
    if items: CONTEXT["departement_id"] = items[0]["id"]

    call_api("GET", "/regions/{region_id}/productions", "Productions d'une région", params={"limit": 5})

    call_api("GET", "/departements/", "Liste départements (Global)")
    call_api("GET", "/departements/search", "Recherche département", params={"q": "be"})
    call_api("GET", "/departements/{departement_id}", "Détail département")
    
    # On récupère une commune depuis le département
    res = call_api("GET", "/departements/{departement_id}/communes", "Communes d'un département")
    items = []
    if isinstance(res, dict): items = res.get("items", res.get("communes", []))
    elif isinstance(res, list): items = res
    if items: CONTEXT["commune_id"] = items[0]["id"]

    call_api("GET", "/departements/{departement_id}/productions", "Productions d'un département")

    call_api("GET", "/communes/", "Liste communes (Global)", params={"limit": 10})
    call_api("GET", "/communes/search", "Recherche commune", params={"q": "ya"})
    call_api("GET", "/communes/{commune_id}", "Détail commune")
    call_api("GET", "/communes/{commune_id}/infrastructures", "Infrastructures d'une commune")
    call_api("GET", "/communes/{commune_id}/productions", "Productions d'une commune")
    call_api("GET", "/communes/{commune_id}/resume", "Résumé commune")

    # --- PHASE 4: PRODUITS ---
    call_api("GET", "/produits/", "Liste produits", 
             extract_id_key=True, context_key="produit_id")
    call_api("GET", "/produits/search", "Recherche produit", params={"q": "ca"})
    call_api("GET", "/produits/{produit_id}", "Détail produit")
    call_api("GET", "/produits/{produit_id}/resume", "Résumé produit")

    # --- PHASE 5: PRODUCTIONS (CORE) ---
    # Récupération d'un ID de production pour les tests détail
    res = call_api("GET", "/productions/", "Liste productions (avec filtres)", 
             params={"limit": 5, "region_id": CONTEXT["region_id"]})
    items = []
    if isinstance(res, dict): items = res.get("items", [])
    if items: CONTEXT["production_id"] = items[0]["id"]

    call_api("GET", "/productions/annees", "Années disponibles")
    call_api("GET", "/productions/saisons", "Saisons disponibles")
    call_api("GET", "/productions/resume", "Résumé global production", params={"annee": 2024})
    call_api("GET", "/productions/par-annee", "Stats par année", params={"produit_id": CONTEXT["produit_id"]})
    call_api("GET", "/productions/par-region", "Stats par région", params={"produit_id": CONTEXT["produit_id"]})
    call_api("GET", "/productions/par-produit", "Stats par produit", params={"region_id": CONTEXT["region_id"]})
    call_api("GET", "/productions/{production_id}", "Détail production")

    # --- PHASE 6: BASSINS DE PRODUCTION ---
    call_api("GET", "/bassins/", "Liste bassins", 
             extract_id_key=True, context_key="bassin_id")
    call_api("GET", "/bassins/search", "Recherche bassin", params={"q": "a"})
    call_api("GET", "/bassins/{bassin_id}", "Détail bassin")
    call_api("GET", "/bassins/{bassin_id}/geojson", "GeoJSON bassin")
    call_api("GET", "/bassins/filiere/{filiere_id}/geojson", "GeoJSON bassins par filière")

    # --- PHASE 7: ZONES HALIEUTIQUES ---
    call_api("GET", "/zones-halieutiques/", "Liste zones halieutiques", 
             extract_id_key=True, context_key="zone_halieutique_id")
    call_api("GET", "/zones-halieutiques/types", "Types de zones")
    call_api("GET", "/zones-halieutiques/{zone_halieutique_id}", "Détail zone")
    call_api("GET", "/zones-halieutiques/{zone_halieutique_id}/geojson", "GeoJSON zone")

    # --- PHASE 8: INFRASTRUCTURES ---
    call_api("GET", "/infrastructures/", "Liste infrastructures", 
             extract_id_key=True, context_key="infrastructure_id")
    call_api("GET", "/infrastructures/types", "Types infrastructures")
    call_api("GET", "/infrastructures/stats", "Stats infrastructures")
    call_api("GET", "/infrastructures/{infrastructure_id}", "Détail infrastructure")
    call_api("GET", "/infrastructures/{infrastructure_id}/geojson", "GeoJSON infrastructure")

    # --- PHASE 9: STATISTIQUES AVANCÉES ---
    call_api("GET", "/statistiques/globales", "Stats globales système")
    call_api("GET", "/statistiques/production", "Stats globales production")
    call_api("GET", "/statistiques/evolution", "Evolution temporelle", 
             params={"produit_id": CONTEXT["produit_id"], "annee_debut": 2015, "annee_fin": 2025})
    call_api("GET", "/statistiques/top-regions", "Top régions", params={"annee": 2024})
    call_api("GET", "/statistiques/top-produits", "Top produits", params={"annee": 2024})
    call_api("GET", "/statistiques/comparaison/annees", "Comparaison années", 
             params={"annee_reference": 2020, "annee_comparaison": 2024})

    # --- PHASE 10: GEOJSON LAYERS ---
    # Note: On limite parfois la réponse pour ne pas saturer le log si la base est énorme
    call_api("GET", "/geojson/regions", "Layer Régions")
    call_api("GET", "/geojson/departements", "Layer Départements", params={"region_id": CONTEXT["region_id"]})
    call_api("GET", "/geojson/communes", "Layer Communes", params={"departement_id": CONTEXT["departement_id"]})
    call_api("GET", "/geojson/zones-halieutiques", "Layer Zones Halieutiques")
    call_api("GET", "/geojson/bassins", "Layer Bassins")
    call_api("GET", "/geojson/infrastructures", "Layer Infrastructures", params={"commune_id": CONTEXT["commune_id"]})

# =============================================================================
# EXÉCUTION
# =============================================================================

if __name__ == "__main__":
    print("\n--- DÉMARRAGE DE L'AUDIT API ---")
    print(f"Fichier de sortie : {CONFIG['OUTPUT_FILE']}")
    print(f"URL de base       : {CONFIG['BASE_URL']}")
    
    try:
        run_audit()
        print("\n--- AUDIT TERMINÉ ---")
        print(f"Consultez le fichier '{CONFIG['OUTPUT_FILE']}' pour les détails.")
    except KeyboardInterrupt:
        print("\nAudit interrompu par l'utilisateur.")
    except Exception as e:
        print(f"\nErreur critique : {e}")