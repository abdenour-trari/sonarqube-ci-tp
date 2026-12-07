# sonarqube-ci-tp
TP5 — SonarQube Cloud + GitHub Actions : analyse qualité d'un projet Python (ENIAD, 5e année Génie IA)

## Objectif

Ce dépôt est le support du TP5 « SonarQube Cloud + GitHub Actions » (ENIAD, 5e année Génie IA, étudiant : Abdenour Trari).

## Contenu

- `src/calculator.py` : fonctions `add`, `subtract`, `multiply`, `divide`.
- `src/reporting.py` : fonctions de rapport de commandes.
- `tests/` : tests unitaires `pytest` avec couverture.
- `.github/workflows/ci.yml` : pipeline CI (tests + analyse SonarQube Cloud).

## Lancer les tests

```bash
pip install -r requirements.txt
pytest -v --cov=src --cov-branch --cov-report=term-missing --cov-report=xml:coverage.xml
```

## Statut CI

Pipeline GitHub Actions (workflow « CI-Tests et SonarQube ») : activation en cours — premier run en attente d'un runner.

