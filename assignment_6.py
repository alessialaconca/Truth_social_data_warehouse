#assignment 6

import json
import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=131.114.50.57;"
    "DATABASE=ProjectAdditionalData2627;"
    "UID=Group_ID_14;"
    "PWD=04AIXZEG;"
    "TrustServerCertificate=yes;"
)

cursor = conn.cursor()

# qui si può cambiare la query per scaricare; abbiamo messo 6%, può essere qualunque numero 5<x=<100
cursor.execute("SELECT TOP 6 PERCENT * FROM events")

columns = [col[0] for col in cursor.description]
data = [dict(zip(columns, row)) for row in cursor.fetchall()]

with open("assignment_6.json", "w", encoding="utf-8") as f:
    json.dump(data, f, default=str)

conn.close()