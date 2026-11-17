import csv
from pathlib import Path

cartella = Path("ale/punto_4")

if not cartella.exists():
    cartella = Path("punto_4")

def aggiungi_primary_key(nome_file, nome_primary_key):
    file_originale = cartella / nome_file
    file_temporaneo = cartella / f"temp_{nome_file}"

    with open(
        file_originale,
        mode="r",
        encoding="utf-8",
        newline=""
    ) as file_input:

        lettore = csv.DictReader(file_input)

        if nome_primary_key in lettore.fieldnames:
            print(nome_primary_key, "è già presente in", nome_file)
            return

        nuove_colonne = [
            nome_primary_key,
            *lettore.fieldnames
        ]

        with open(
            file_temporaneo,
            mode="w",
            encoding="utf-8",
            newline=""
        ) as file_output:

            scrittore = csv.DictWriter(
                file_output,
                fieldnames=nuove_colonne
            )

            scrittore.writeheader()

            for nuovo_id, riga in enumerate(lettore, start=1):
                riga[nome_primary_key] = nuovo_id
                scrittore.writerow(riga)

    file_temporaneo.replace(file_originale)

    print(nome_primary_key, "aggiunta a", nome_file)

aggiungi_primary_key(
    nome_file="quotes.csv",
    nome_primary_key="QuoteId"
)