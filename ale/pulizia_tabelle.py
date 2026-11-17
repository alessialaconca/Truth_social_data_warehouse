import csv
from pathlib import Path

cartella = Path("ale/punto_4")

if not cartella.exists():
    cartella = Path("punto_4")

def pulisci_csv(nome_file, colonna_id, colonne_da_rimuovere):
    file_originale = cartella / nome_file
    file_temporaneo = cartella / f"temp_{nome_file}"

    id_gia_scritti = set()

    with open(
        file_originale,
        mode="r",
        encoding="utf-8",
        newline=""
    ) as file_input:

        lettore = csv.DictReader(file_input)

        colonne_da_mantenere = [
            colonna
            for colonna in lettore.fieldnames
            if colonna not in colonne_da_rimuovere
        ]

        with open(
            file_temporaneo,
            mode="w",
            encoding="utf-8",
            newline=""
        ) as file_output:

            scrittore = csv.DictWriter(
                file_output,
                fieldnames=colonne_da_mantenere
            )

            scrittore.writeheader()

            for riga in lettore:
                valore_id = riga[colonna_id]

                # mantiene una sola riga per ogni ID
                if valore_id not in id_gia_scritti:
                    nuova_riga = {
                        colonna: riga[colonna]
                        for colonna in colonne_da_mantenere
                    }

                    scrittore.writerow(nuova_riga)
                    id_gia_scritti.add(valore_id)

    # sostituisce il file originale
    file_temporaneo.replace(file_originale)

    print(nome_file, "- righe rimaste:", len(id_gia_scritti))



pulisci_csv(
    nome_file="media.csv",
    colonna_id="id_media",
    colonne_da_rimuovere=["truth_id"]
)

pulisci_csv(
    nome_file="urls.csv",
    colonna_id="id_ext_url",
    colonne_da_rimuovere=["truth_id"]
)

pulisci_csv(
    nome_file="hashtags.csv",
    colonna_id="id_hashtag",
    colonne_da_rimuovere=["truth_id"]
)