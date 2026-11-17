
import csv
from pathlib import Path

# individua la cartella punto_4
cartella = Path("ale/punto_4")

if not cartella.exists():
    cartella = Path("punto_4")

file_events = cartella / "events.csv"
file_temporaneo = cartella / "events_temp.csv"
file_event_dates = cartella / "EventDates.csv"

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
    file_events,
    mode="r",
    encoding="utf-8",
    newline=""
) as file_input:

    lettore = csv.DictReader(file_input)

    # DateId rimane in events perché è la chiave esterna
    colonne_da_rimuovere = {
        "MonthId",
        "EventDay",
        "EventMonth",
        "EventSeason",
        "EventYear"
    }

    colonne_events = [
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
            fieldnames=colonne_events
        )

        scrittore.writeheader()

        for riga in lettore:

            date_id = riga["DateId"]

            # salva una sola riga per ogni data
            if date_id not in date_trovate:
                date_trovate[date_id] = {
                    "DateId": riga["DateId"],
                    "MonthId": riga["MonthId"],
                    "EventDay": riga["EventDay"],
                    "EventMonth": riga["EventMonth"],
                    "EventSeason": riga["EventSeason"],
                    "EventYear": riga["EventYear"]
                }

            # scrive events senza le colonne spostate
            nuova_riga = {
                colonna: riga[colonna]
                for colonna in colonne_events
            }

            scrittore.writerow(nuova_riga)

# sostituisce events.csv con la nuova versione
file_temporaneo.replace(file_events)

# crea EventDates.csv
with open(
    file_event_dates,
    mode="w",
    encoding="utf-8",
    newline=""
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

print("Creata:", file_event_dates)
print("Numero di date:", len(date_trovate))
print("Aggiornato:", file_events)