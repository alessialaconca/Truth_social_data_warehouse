"""Punto 6: scarica almeno il 5% della tabella events di ProjectAdditionalData2627
e lo salva in un file JSON (qui il 6%, per stare sopra la soglia)."""

import getpass
import json
from pathlib import Path

import pyodbc

FILE_JSON = Path(__file__).resolve().parent / "assignment_6.json"

connessione = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=131.114.50.57;"
    "DATABASE=ProjectAdditionalData2627;"
    "UID=Group_ID_14;"
    f"PWD={getpass.getpass('Password del database: ')};"
    "TrustServerCertificate=yes;"
)
cursore = connessione.cursor()
cursore.execute("SELECT TOP 6 PERCENT * FROM events")

# Ogni riga diventa un dizionario {nome colonna: valore}
colonne = [descrizione[0] for descrizione in cursore.description]
eventi = [dict(zip(colonne, riga)) for riga in cursore.fetchall()]
connessione.close()

# default=str: le date (datetime) non sono serializzabili in JSON, le salviamo come testo
with open(FILE_JSON, "w", encoding="utf-8") as f:
    json.dump(eventi, f, default=str)

print("Eventi salvati:", len(eventi))
