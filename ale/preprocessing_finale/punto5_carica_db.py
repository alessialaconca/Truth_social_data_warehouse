"""Punto 5: carica i CSV del punto 4 nelle tabelle *_python del database.

Le tabelle devono esistere già (script punto3_schema.sql).
Si usa pyodbc con fast_executemany e inserimenti a blocchi, per non caricare
centinaia di migliaia di righe una alla volta.
"""

import csv
import getpass
from pathlib import Path

import pyodbc

CARTELLA_CSV = Path(__file__).resolve().parent.parent.parent / "punto_4_corretto"
BLOCCO = 50_000   # righe inviate al server per ogni executemany

# Ogni tabella: nome nel DB, file CSV, colonne del DB nello stesso ordine del CSV.
# Prima le dimensioni, poi fatti e tabelle ponte (che hanno chiavi esterne verso di esse).
TABELLE = [
    ("EventDates_python", "EventDates.csv",
     [("DateId", "int"), ("MonthId", "int"), ("EventDay", "int"), ("EventMonth", "int"),
      ("EventSeason", "str"), ("EventYear", "int")]),
    ("Media_python", "media.csv",
     [("MediaId", "int"), ("MediaFormat", "str"), ("MediaSize", "float")]),
    ("Users_python", "users.csv",
     [("UserId", "int"), ("Username", "str"), ("FollowerCount", "int")]),
    ("Hashtags_python", "hashtags.csv",
     [("HashtagId", "int"), ("FirstSeen", "int"), ("HashtagName", "str")]),
    ("Truths_python", "truths.csv",
     [("TruthId", "bigint"), ("IsRetruth", "bool"), ("IsReply", "bool"), ("LikeCount", "int"),
      ("RetruthCount", "int"), ("ReplyCount", "int"), ("TruthRetruthed", "bigint"),
      ("Category", "str"), ("OriginalTruth", "bigint")]),
    ("Events_python", "events.csv",
     [("EventId", "int"), ("EventType", "str"), ("TruthId", "bigint"), ("UserId", "int"),
      ("DateId", "int"), ("EventDateTimeET", "ora"), ("AuthorId", "int")]),
    ("TruthHashtag_python", "TruthHashtag.csv", [("HashtagId", "int"), ("TruthId", "bigint")]),
    ("TruthMedia_python", "TruthMedia.csv", [("MediaId", "int"), ("TruthId", "bigint")]),
]

# Per ogni tipo: come convertire il testo del CSV e come dichiararlo a pyodbc
TIPI = {
    "int":    (lambda v: int(float(v)), (pyodbc.SQL_INTEGER, 0, 0)),
    "bigint": (lambda v: int(float(v)), (pyodbc.SQL_BIGINT, 0, 0)),
    "float":  (float, (pyodbc.SQL_DOUBLE, 0, 0)),
    "str":    (str, (pyodbc.SQL_WVARCHAR, 512, 0)),
    "bool":   (lambda v: v == "True", (pyodbc.SQL_BIT, 0, 0)),
    "ora":    (lambda v: int(v.replace(":", "")), (pyodbc.SQL_INTEGER, 0, 0)),  # 20:58:29 -> 205829
}


def leggi_righe(nome_file, tipi):
    """Legge il CSV e converte ogni valore; la cella vuota diventa NULL (None)."""
    with open(CARTELLA_CSV / nome_file, newline="", encoding="utf-8") as f:
        lettore = csv.reader(f)
        next(lettore)   # salta l'intestazione
        for riga in lettore:
            yield [None if v == "" else TIPI[t][0](v) for v, t in zip(riga, tipi)]


def carica(cursore, tabella, nome_file, colonne):
    nomi = [nome for nome, _ in colonne]
    tipi = [tipo for _, tipo in colonne]
    query = (f"INSERT INTO dbo.{tabella} ({', '.join(nomi)}) "
             f"VALUES ({', '.join('?' for _ in nomi)})")

    blocco, totale = [], 0
    for riga in leggi_righe(nome_file, tipi):
        blocco.append(riga)
        if len(blocco) == BLOCCO:
            cursore.setinputsizes([TIPI[t][1] for t in tipi])
            cursore.executemany(query, blocco)
            totale += len(blocco)
            blocco = []
    if blocco:
        cursore.setinputsizes([TIPI[t][1] for t in tipi])
        cursore.executemany(query, blocco)
        totale += len(blocco)
    print(f"{tabella}: {totale} righe")


connessione = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=131.114.50.57;"
    "DATABASE=Group_ID_14_DB;"
    "UID=Group_ID_14;"
    f"PWD={getpass.getpass('Password del database: ')};"
    "TrustServerCertificate=yes;"
)
cursore = connessione.cursor()
cursore.fast_executemany = True

# Svuota le tabelle in ordine inverso (prima chi ha chiavi esterne)
for tabella, _, _ in reversed(TABELLE):
    cursore.execute(f"DELETE FROM dbo.{tabella}")

# Utente fittizio -1 (eventi di utenti anonimi), come nello script SQL del punto 3
cursore.execute("INSERT INTO dbo.Users_python (UserId, Username, FollowerCount) VALUES (-1, NULL, NULL)")

for tabella, nome_file, colonne in TABELLE:
    carica(cursore, tabella, nome_file, colonne)

connessione.commit()
connessione.close()
