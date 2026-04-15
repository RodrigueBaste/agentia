from langchain_openai import ChatOpenAI
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from langchain_experimental.tools import PythonREPLTool
import os
from dotenv import load_dotenv

load_dotenv(".env")
load_dotenv(".env.local", override=True)


@tool
def get_client_info(nom: str):
    """Récupère les informations d'un client (nom, email, solde) depuis la base de données."""
    from tools.database import get_client
    client = get_client(nom)
    if client:
        return f"Client trouvé : ID {client[0]}, Nom {client[1]}, Email {client[2]}, Solde {client[3]}"
    return "Aucun client trouvé avec ce nom."

@tool
def info_produit(query: str):
    """Recherche un produit par nom ou identifiant exact (ex: P001). 
    Si vous cherchez par catégorie ou voulez voir tout le catalogue, utilisez lister_produits."""
    from tools.database import rechercher_produit
    return rechercher_produit(query)

@tool
def lister_produits(input: str = ""):
    """Affiche le catalogue complet des produits (ID, nom, prix, stock). 
    À utiliser pour les recommandations ou les recherches par catégorie."""
    from tools.database import lister_tous_les_produits
    return lister_tous_les_produits()

@tool
def obtenir_cours(action: str):
    """Obtient le prix actuel et la variation de marché d'une action."""
    from tools.finance import obtenir_cours_action
    return obtenir_cours_action(action)

@tool
def analyser_risque_portefeuille(nom_client: str):
    """Analyse les actifs les plus risqués d'un client en se basant sur les données PostgreSQL (D1)."""
    from tools.database import get_actifs_risques
    return get_actifs_risques(nom_client)

@tool
def evaluer_portefeuille(portefeuille: str):
    """Évalue la valeur d'un portefeuille (format strict : 'AAPL:10|MSFT:5')."""
    from tools.portefeuille import calculer_valeur_portefeuille
    return calculer_valeur_portefeuille(portefeuille)

@tool
def acheter_produit(client_nom: str, produit_id: str, quantite: int):
    """Simule l'achat d'un produit par un client."""
    from tools.database import get_client, get_produit
    
    client = get_client(client_nom)
    produit = get_produit(produit_id)
    
    if not client or not produit:
        return "Erreur : Client ou Produit introuvable."
    
    prix_total = produit[2] * quantite
    if client[3] < prix_total:
        return "Erreur : Solde insuffisant."
    
    return f"Transaction réussie ! {quantite}x {produit[1]} achetés pour {prix_total:.2f}€. Nouveau solde : {client[3] - prix_total:.2f}€"


llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

from langchain_community.tools.tavily_search import TavilySearchResults
recherche_web = TavilySearchResults(
    max_results=3,
    description="Utile pour rechercher sur internet des actualités financières, informations sur une entreprise ou des données récentes non couvertes par les autres outils."
)

interpreteur_python = PythonREPLTool()
interpreteur_python.description = (
    "Exécute du code Python pour des calculs complexes ou traitements "
    "de données non couverts par les autres outils. "
    "Entrée : code Python valide sous forme de chaîne."
)

tools = [
    get_client_info, 
    info_produit,
    lister_produits,
    obtenir_cours, 
    analyser_risque_portefeuille,
    evaluer_portefeuille, 
    acheter_produit,
    recherche_web,
    interpreteur_python
]


import os
from dotenv import load_dotenv

load_dotenv(".env")
load_dotenv(".env.local", override=True)


prompt = ChatPromptTemplate.from_messages([
    ("system", "Tu es un assistant financier expert. Utilise les outils pour répondre avec précision."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])


chat_history_store = InMemoryChatMessageHistory()

agent = create_openai_tools_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)


def run_agent(user_input, chat_history=None):
    if chat_history is None:
        chat_history = []
    return agent_executor.invoke({
        "input": user_input,
        "chat_history": chat_history
    })

def creer_agent():
    """Fonction pour main.py pour obtenir l'agent."""
    return agent_executor

def interroger_agent(agent, question, chat_history=None):
    """Fonction pour main.py pour interroger l'agent."""
    history = chat_history if chat_history is not None else chat_history_store.messages
    result = agent.invoke({"input": question, "chat_history": history})
    chat_history_store.add_user_message(question)
    chat_history_store.add_ai_message(result['output'])
    print(f"\nRéponse : {result['output']}")
    return result