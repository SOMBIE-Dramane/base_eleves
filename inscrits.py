import sqlite3
import os

# Création du dossier data si besoin
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

DB_PATH = os.path.join(DATA_DIR, "inscriptions.db")

def init_db():
    """Créer la table si elle n'existe pas."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS personnes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prenom TEXT NOT NULL,
            nom TEXT NOT NULL,
            photo TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def ajouter_personne(prenom, nom, photo):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO personnes (prenom, nom, photo) VALUES (?, ?, ?)", (prenom, nom, photo))
    conn.commit()
    conn.close()

def personne_existe(prenom, nom):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM personnes WHERE prenom=? AND nom=?", (prenom, nom))
    existe = cur.fetchone() is not None
    conn.close()
    return existe

def lire_personnes():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT prenom, nom, photo FROM personnes")
    data = cur.fetchall()
    conn.close()
    return data
