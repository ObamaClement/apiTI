print("=" * 60)
print("  TEST FINAL - PHASE 7 :  TOUS LES ROUTERS")
print("=" * 60 + "\n")

try:
    from app.routers import api_router
    
    print(f"✅ api_router importé avec succès")
    print(f"   Total routes: {len(api_router.routes)}\n")
    
    # Compter les routes par tag
    routers_info = [
        ("sources", "/sources"),
        ("filieres", "/filieres"),
        ("categories", "/categories"),
        ("regions", "/regions"),
        ("departements", "/departements"),
        ("communes", "/communes"),
        ("produits", "/produits"),
        ("productions", "/productions"),
        ("bassins", "/bassins"),
        ("zones-halieutiques", "/zones-halieutiques"),
        ("infrastructures", "/infrastructures"),
        ("statistiques", "/statistiques"),
        ("geojson", "/geojson"),
    ]
    
    for name, prefix in routers_info:
        count = sum(1 for r in api_router.routes if hasattr(r, 'path') and r.path.startswith(prefix))
        print(f"  ✅ {name}: {count} endpoints")
    
    print("\n" + "=" * 60)
    print(f"  ✅ PHASE 7 TERMINÉE - {len(routers_info)} ROUTERS")
    print("=" * 60)

except Exception as e:
    print(f"❌ Erreur:  {e}")
    import traceback
    traceback.print_exc()