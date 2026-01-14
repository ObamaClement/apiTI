.PHONY: help install run test clean migrate

help:
	@echo "Commandes disponibles:"
	@echo "  make install    - Installer les dépendances"
	@echo "  make run        - Lancer le serveur"
	@echo "  make test       - Exécuter les tests"
	@echo "  make clean      - Nettoyer les fichiers temporaires"
	@echo "  make migrate    - Créer une migration"
	@echo "  make upgrade    - Appliquer les migrations"

install:
	pip install -r requirements.txt

run:
	uvicorn main:app --reload

test:
	pytest tests/ -v --cov=app

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage

migrate:
	alembic revision --autogenerate -m "$(msg)"

upgrade:
	alembic upgrade head

downgrade:
	alembic downgrade -1
