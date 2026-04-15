# Projet Agent Financier IA - TP Final

## Description
Ce projet implémente un agent financier intelligent capable d'interagir avec une base de données PostgreSQL, de récupérer des données boursières en temps réel, de réaliser des recherches web et de conserver la mémoire d'une conversation.

## Fonctionnalités (Barème TP)
- **A1/D1** : Base de données PostgreSQL (Docker) avec gestion des actifs risqués.
- **A2** : Cours réels via `yfinance`.
- **A3** : Recherche web temps réel via `TavilySearch`.
- **B1** : Calcul de valeur et variation de portefeuille.
- **B2** : Interpréteur Python sécurisé (`PythonREPLTool`).
- **C1** : Interface Web interactive via **Streamlit**.
- **C2** : Mémoire conversationnelle persistante (`ConversationBufferMemory`).

## Installation et Lancement Rapide

### Pré-requis
- Docker et Docker Compose installés.
- Python 3.10+.
- Une clé API OpenAI et Tavily dans un fichier `.env`.

### Démarrage Automatisé
Pour lancer l'intégralité du projet (Base de données, Dépendances, Scénarios), utilisez simplement :
```bash
./start.sh
```

### Interface Web (Optionnel)
Pour utiliser l'agent via l'interface graphique Streamlit :
```bash
.venv/Scripts/streamlit run app.py
```

## Structure du Projet
- `agent.py` : Cœur de l'Agent LangChain.
- `api_server.py` : API REST FastAPI (Endpoint : `/api/agent/query`).
- `init_db.py` : Script de peuplement de la base PostgreSQL.
- `tools/` : Définition des outils financiers et base de données.
- `main.py` : Menu interactif pour l'évaluation des scénarios.
