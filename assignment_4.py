
import csv
import shutil
from pathlib import Path

# i dati si leggono da punto_1 e i risultati si salvano in punto_4
cartella = Path("punto_1")
cartella_output = Path("punto_4")
cartella_output.mkdir(exist_ok=True)

file_events = cartella / "events.csv"
file_event_dates = cartella_output / "EventDates.csv"

colonne_event_dates = [
    "DateId",
    "MonthId",
    "EventDay",
    "EventMonth",
    "EventSeason",
    "EventYear"
]

date_trovate = {}

# crea il nuovo events senza le colonne spostate
with open(
    file_events, "r"
) as file_input:

    lettore = csv.DictReader(file_input)

    # DateId rimane in events perché è la chiave esterna;
    # stesso ordine delle colonne usato nel caricamento del punto 5
    colonne_events = [
        "event_id",
        "event_type",
        "truth_id",
        "user_id",
        "DateId",
        "EventTime",
        "author"
    ]

    with open(
        cartella_output / "events.csv", "w"
    ) as file_output:

        scrittore = csv.DictWriter(
            file_output,
            fieldnames=colonne_events
        )

        scrittore.writeheader()

        for riga in lettore:

            date_id = riga["DateId"]

            if date_id not in date_trovate:
                date_trovate[date_id] = {
                    "DateId": riga["DateId"],
                    "MonthId": riga["MonthId"],
                    "EventDay": riga["EventDay"],
                    "EventMonth": riga["EventMonth"],
                    "EventSeason": riga["EventSeason"],
                    "EventYear": riga["EventYear"]
                }

            nuova_riga = {
                colonna: riga[colonna]
                for colonna in colonne_events
            }

            scrittore.writerow(nuova_riga)

with open(
    file_event_dates, "w"
) as file_output:

    scrittore = csv.DictWriter(
        file_output,
        fieldnames=colonne_event_dates
    )

    scrittore.writeheader()

    date_ordinate = sorted(
        date_trovate.values(),
        key=lambda riga: int(riga["DateId"])
    )

    scrittore.writerows(date_ordinate)

# -----


def leggi_csv(nome_file):
    percorso = cartella / nome_file

    with open(percorso, "r") as file:
        return list(csv.DictReader(file))

events = leggi_csv("events.csv")
hashtags = leggi_csv("hashtags.csv")
media = leggi_csv("media.csv")
truths = leggi_csv("truths.csv")
users = leggi_csv("users.csv")


def crea_tabella_ponte(
    file_input,
    file_output,
    colonna_input_1,
    colonna_input_2,
    colonna_output_1,
    colonna_output_2
):
    with open(
        cartella / file_input, "r"
    ) as file_letto:

        lettore = csv.DictReader(file_letto)

        with open(
            cartella_output / file_output, "w"
        ) as file_scritto:

            colonne = [colonna_output_1, colonna_output_2]

            scrittore = csv.DictWriter(
                file_scritto,
                fieldnames=colonne
            )

            scrittore.writeheader()

            for riga in lettore:
                primo_id = riga[colonna_input_1]
                secondo_id = riga[colonna_input_2]

                if primo_id != "" and secondo_id != "":
                    scrittore.writerow({
                        colonna_output_1: primo_id,
                        colonna_output_2: secondo_id
                    })


crea_tabella_ponte(
    "media.csv",
    "TruthMedia.csv",
    "id_media",
    "truth_id",
    "MediaId",
    "TruthId"
)

crea_tabella_ponte(
    "hashtags.csv",
    "TruthHashtag.csv",
    "id_hashtag",
    "truth_id",
    "HashtagId",
    "TruthId"
)

# -------

def pulisci_csv(nome_file, colonna_id, colonne_da_rimuovere):
    file_originale = cartella / nome_file
    file_pulito = cartella_output / nome_file

    id_gia_scritti = set()

    with open(
        file_originale, "r"
    ) as file_input:

        lettore = csv.DictReader(file_input)

        colonne_da_mantenere = [
            colonna
            for colonna in lettore.fieldnames
            if colonna not in colonne_da_rimuovere
        ]

        with open(
            file_pulito, "w"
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

    print(nome_file, "- righe rimaste:", len(id_gia_scritti))



pulisci_csv(
    nome_file="media.csv",
    colonna_id="id_media",
    colonne_da_rimuovere=["truth_id"]
)

pulisci_csv(
    nome_file="hashtags.csv",
    colonna_id="id_hashtag",
    colonne_da_rimuovere=["truth_id", "stesso_id"]
)

# truths e users non cambiano: si copiano in punto_4
shutil.copy(cartella / "truths.csv", cartella_output / "truths.csv")
shutil.copy(cartella / "users.csv", cartella_output / "users.csv")
