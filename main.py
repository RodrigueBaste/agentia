
import os
from dotenv import load_dotenv
from agent import creer_agent, interroger_agent



# Partie Intitulé Points Difficulté
# A1 Base de données MySql/Postgres 2 pts Facile
# A2 Cours boursiers réels (yfinance) 2 pts Facile
# A3 Recherche web (TavilySearch) 2 pts Moyen (genre si c'est une question d'actualite dont le LLM n'a pas connaissance)
# B1 Calcul de portefeuille boursier 2 pts Moyen
# B2 PythonREPLTool 4 pts Difficile
# C1 Interface Streamlit 2 pts Facile
# C2 Mémoire conversationnelle 2 pts Moyen
# D1 Api Rest Python + tool + database 4 pts Difficile
# TOTAL 20 pts

load_dotenv()

SCENARIOS = {
    "1": (
        "A1 – Base de Données (Marie Dupont)",
        "Quelles sont les informations du client Marie Dupont ? Quel est son solde ?"
    ),
    "2": (
        "A2 – Cours Boursiers Réels (AAPL)",
        "Donne-moi le cours actuel d'Apple (AAPL) et sa variation du jour."
    ),
    "3": (
        "A3 – Recherche Web (Tavily)",
        "Quelles sont les actualités d'Apple aujourd'hui et les derniers résultats de LVMH ?"
    ),
    "4": (
        "B1 – Calcul de Portefeuille",
        "Calcule la valeur totale et la variation de ce portefeuille : AAPL:10|MSFT:5."
    ),
    "5": (
        "B2 – PythonREPL (Statistiques)",
        "Utilise Python pour trier ces actions par prix croissant : AAPL, MSFT, TSLA, AMZN."
    ),
    "6": (
        "C2 – Mémoire Conversationnelle (Challenge 3 questions)",
        [
            "Donne-moi les infos du client Sophie Bernard",
            "Quel produit informatique lui recommandes-tu ?",
            "Calcule le prix TTC et dis-moi si elle peut se le permettre par rapport à son solde"
        ]
    ),
    "7": (
        "D1 – API & Analyse de Risque",
        "Quels sont les actifs les plus risqués de Marie Dupont dans son portefeuille PostgreSQL ?"
    ),
}


def afficher_menu():
    print("\n" + "="*60)
    print("        PROJET FINAL — EVALUATION AUTOMATISÉE")
    print("="*60)
    for num, (titre, _) in SCENARIOS.items():
        print(f"  {num}. {titre}")
    print("  quit — Quitter")
    print("="*60)


if __name__ == "__main__":
    print("Initialisation de l'agent...")
    agent = creer_agent()
    print("Agent prêt.")

    while True:
        afficher_menu()
        choix = input("\nVotre choix : ").strip().lower()

        if choix in ("quit", "exit", "q"):
            print("\nAu revoir !")
            break
        elif choix in SCENARIOS:
            titre, questions = SCENARIOS[choix]
            print(f"\n>>> {titre}")
            
            # Gestion des scénarios multi-questions (C2)
            if isinstance(questions, list):
                for i, q in enumerate(questions, 1):
                    print(f"\n--- Question {i} : {q} ---")
                    interroger_agent(agent, q)
            else:
                interroger_agent(agent, questions)
        else:
            print(f"\n  Choix invalide '{choix}'. Entrez un numéro entre 1 et 7, ou 'quit'.")



