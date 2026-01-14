# Documentation des Endpoints API

## Régions

### GET /api/regions
Liste toutes les régions du Cameroun

**Paramètres:**
- `limit` (int): Nombre de résultats (défaut: 20)
- `offset` (int): Décalage pour pagination (défaut: 0)

**Réponse:**
```json
{
  "status": "success",
  "count": 10,
  "data": [...]
}
```

### GET /api/regions/{id}
Détails d'une région spécifique

**Réponse:**
```json
{
  "status": "success",
  "data": {
    "id": 1,
    "nom": "Centre",
    "code_region": "CE",
    ...
  }
}
```

## Plus d'informations

Consultez la documentation interactive :
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
