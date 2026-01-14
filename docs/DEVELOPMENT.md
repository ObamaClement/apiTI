# Guide de Développement

## Structure du Projet

```
app/
├── core/         # Configuration centrale
├── models/       # Modèles SQLAlchemy (ORM)
├── schemas/      # Schémas Pydantic (validation)
├── repositories/ # Accès données (CRUD)
├── services/     # Logique métier
├── routers/      # Endpoints API
└── utils/        # Utilitaires
```

## Flux de données

```
Request → Router → Service → Repository → Database
                      ↓
Response ← Router ← Service ← Repository ← Database
```

## Ajout d'un nouvel endpoint

1. Créer le modèle dans `app/models/`
2. Créer les schémas dans `app/schemas/`
3. Créer le repository dans `app/repositories/`
4. Créer le service dans `app/services/`
5. Créer le router dans `app/routers/`
6. Enregistrer le router dans `main.py`

## Conventions de code

- Noms de fichiers: snake_case
- Noms de classes: PascalCase
- Noms de fonctions: snake_case
- Utiliser les type hints
- Documenter avec docstrings
