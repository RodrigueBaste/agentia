import psycopg2
import os
import time
from dotenv import load_dotenv

load_dotenv()

def init_db():
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("Erreur : DATABASE_URL non trouvé dans .env")
        return

    conn = None
    for i in range(15):
        try:
            conn = psycopg2.connect(db_url)
            print("Connexion à PostgreSQL réussie !")
            break
        except Exception:
            print(f"Attente de PostgreSQL... ({i+1}/15)")
            time.sleep(2)
    
    if not conn:
        print("Erreur : Impossible de se connecter à PostgreSQL après 30 secondes.")
        return

    try:
        c = conn.cursor()
        
        print("Initialisation du schéma PostgreSQL...")
        
        c.execute('DROP TABLE IF EXISTS portefeuilles CASCADE')
        c.execute('DROP TABLE IF EXISTS clients CASCADE')
        c.execute('DROP TABLE IF EXISTS produits CASCADE')
        
        c.execute('''CREATE TABLE clients (
                        id TEXT PRIMARY KEY,
                        nom TEXT NOT NULL,
                        email TEXT,
                        ville TEXT,
                        solde_compte REAL,
                        type_compte TEXT,
                        date_inscription TEXT,
                        achats_total REAL
                    )''')

        c.execute('''CREATE TABLE produits (
                        id TEXT PRIMARY KEY,
                        nom TEXT NOT NULL,
                        prix_ht REAL NOT NULL,
                        stock INTEGER
                    )''')

        c.execute('''CREATE TABLE portefeuilles (
                        id SERIAL PRIMARY KEY,
                        id_client TEXT REFERENCES clients(id),
                        symbole TEXT NOT NULL,
                        quantite REAL NOT NULL,
                        prix_achat REAL,
                        risque_score INTEGER CHECK (risque_score BETWEEN 1 AND 10)
                    )''')

        clients_data = [
            ('C001', 'Marie Dupont', 'marie.dupont@email.fr', 'Paris', 15420.50, 'Premium', '2021-03-15', 8750.00),
            ('C002', 'Jean Martin', None, None, 3200.00, 'Standard', None, 0.0),
            ('C003', 'Sophie Bernard', None, None, 28900.00, 'VIP', None, 0.0),
            ('C004', 'Lucas Petit', None, None, 750.00, 'Standard', None, 0.0)
        ]
        
        produits_data = [
            ('P001', 'Ordinateur portable Pro', 899.00, 45),
            ('P002', 'Souris ergonomique', 49.90, 120),
            ('P003', 'Bureau réglable', 350.00, 18),
            ('P004', 'Casque audio sans fil', 129.00, 67),
            ('P005', 'Écran 27 pouces 4K', 549.00, 30)
        ]

        portefeuilles_data = [
            ('C001', 'AAPL', 10, 150.0, 3), 
            ('C001', 'BTC-USD', 0.5, 45000.0, 9), 
            ('C001', 'TSLA', 5, 200.0, 7), 
            ('C003', 'MSFT', 20, 300.0, 2)
        ]
        
        c.executemany('''INSERT INTO clients 
                         (id, nom, email, ville, solde_compte, type_compte, date_inscription, achats_total) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s, %s)''', clients_data)
                         
        c.executemany('''INSERT INTO produits 
                         (id, nom, prix_ht, stock) 
                         VALUES (%s, %s, %s, %s)''', produits_data)

        c.executemany('''INSERT INTO portefeuilles 
                         (id_client, symbole, quantite, prix_achat, risque_score) 
                         VALUES (%s, %s, %s, %s, %s)''', portefeuilles_data)
                         
        conn.commit()
        conn.close()
        print("Base de données PostgreSQL initialisée avec succès.")
    except Exception as e:
        print(f"Erreur lors de l'initialisation : {e}")

if __name__ == "__main__":
    init_db()
