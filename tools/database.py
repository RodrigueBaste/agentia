import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    """Retourne une connexion PostgreSQL à la base projet_db."""
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        raise ValueError("DATABASE_URL non configuré dans le fichier .env")
    return psycopg2.connect(db_url)

def rechercher_client(query: str) -> str:
    """Recherche un client par nom ou par identifiant dans la base PostgreSQL."""
    try:
        conn = get_connection()
        c = conn.cursor()
        query_clean = query.strip()
        
        # Recherche par ID exact ou pseudo-recherche par LIKE (PostgreSQL utilise %s)
        c.execute("SELECT id, nom, email, ville, solde_compte, type_compte FROM clients WHERE id = %s OR nom ILIKE %s", 
                  (query_clean.upper(), f"%{query_clean}%"))
        result = c.fetchone()
        conn.close()
        
        if result:
            # id(0), nom(1), email(2), ville(3), solde(4), type(5)
            return f"Client : {result[1]} | Solde : {result[4]:.2f} € | Type de compte : {result[5]}"
        return f"Aucun client trouvé pour : '{query}'"
    except Exception as e:
        return f"Erreur base de données : {str(e)}"

def rechercher_produit(query: str) -> str:
    """Recherche un produit par nom ou identifiant dans la base PostgreSQL. Retourne prix HT, TVA, prix TTC, stock."""
    try:
        conn = get_connection()
        c = conn.cursor()
        query_clean = query.strip()
        
        c.execute("SELECT id, nom, prix_ht, stock FROM produits WHERE id = %s OR nom ILIKE %s", 
                  (query_clean.upper(), f"%{query_clean}%"))
        result = c.fetchone()
        conn.close()
        
        if result:
            # id(0), nom(1), prix_ht(2), stock(3)
            prix_ht = result[2]
            tva = prix_ht * 0.20
            prix_ttc = prix_ht + tva
            stock = result[3]
            return (f"Produit : {result[1]} | Prix HT : {prix_ht:.2f} € "
                    f"| TVA : {tva:.2f} € | Prix TTC : {prix_ttc:.2f} € | Stock : {stock}")
        return f"Aucun produit trouvé pour : '{query}'"
    except Exception as e:
        return f"Erreur base de données : {str(e)}"

def lister_tous_les_clients(query: str = "") -> str:
    """Retourne la liste complète de tous les clients."""
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, nom, type_compte, solde_compte FROM clients")
        results = c.fetchall()
        conn.close()
        
        res_str = "Liste des clients :\n"
        for r in results:
            res_str += f"  {r[0]} : {r[1]} | {r[2]} | Solde : {r[3]:.2f} €\n"
        return res_str
    except Exception as e:
        return f"Erreur base de données : {str(e)}"

def lister_tous_les_produits() -> str:
    """Retourne la liste complète de tous les produits avec leurs infos."""
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, nom, prix_ht, stock FROM produits")
        results = c.fetchall()
        conn.close()
        
        res_str = "Catalogue des produits :\n"
        for r in results:
            prix_ttc = r[2] * 1.20 # TVA 20%
            res_str += f"  ID: {r[0]} | Nom: {r[1]} | Prix HT: {r[2]:.2f} € | Prix TTC (20%): {prix_ttc:.2f} € | Stock: {r[3]}\n"
        return res_str
    except Exception as e:
        return f"Erreur base de données : {str(e)}"

def get_client(nom: str):
    """Récupère un client par son nom."""
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, nom, email, solde_compte FROM clients WHERE nom ILIKE %s", (f"%{nom}%",))
        result = c.fetchone()
        conn.close()
        return result
    except:
        return None

def get_produit(id_produit: str):
    """Récupère un produit par son ID."""
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, nom, prix_ht, stock FROM produits WHERE id = %s", (id_produit,))
        result = c.fetchone()
        conn.close()
        return result
    except:
        return None

def get_actifs_risques(nom_client: str) -> str:
    """Récupère les actifs les plus risqués d'un client (D1 requirement)."""
    try:
        conn = get_connection()
        c = conn.cursor()
        # On suppose une table 'portefeuilles' liée aux clients par 'client_id'
        c.execute("""
            SELECT p.symbole, p.quantite, p.risque_score 
            FROM portefeuilles p
            JOIN clients c ON p.id_client = c.id
            WHERE c.nom ILIKE %s
            ORDER BY p.risque_score DESC
        """, (f"%{nom_client}%",))
        results = c.fetchall()
        conn.close()
        
        if not results:
            return f"Aucun actif trouvé pour le portefeuille de {nom_client}."
            
        res = f"Actifs risqués pour {nom_client} :\n"
        for r in results:
            res += f"  - {r[0]} (Quantité: {r[1]}) | Score de Risque: {r[2]}/10\n"
        return res
    except Exception as e:
        return f"Erreur technique lors de l'analyse du risque : {str(e)}"

