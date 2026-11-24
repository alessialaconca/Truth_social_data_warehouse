
import csv
from pathlib import Path

cartella= Path('punto_4_corretto')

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

#  se events.csv è già stato diviso (niente MonthId) non si rifà
with open(file_events, encoding="utf-8", newline="") as f:
    events_da_dividere = "MonthId" in csv.DictReader(f).fieldnames

if not events_da_dividere:
    print("events.csv è già stato diviso: EventDates non viene ricreata")
else:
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

        # CORRETTO: si scrive in un file temporaneo, non nel file che si sta leggendo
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

    # CORRETTO: solo ora il file temporaneo sostituisce events.csv
    file_temporaneo.replace(file_events)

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

    print("Creata EventDates.csv con", len(date_trovate), "date")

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
            cartella / file_output, "w"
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

# -------

def pulisci_csv(nome_file, colonna_id, colonne_da_rimuovere):
    file_originale = cartella / nome_file
    file_temporaneo = cartella / f"temp_{nome_file}"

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
            file_temporaneo, "w"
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


# CORRETTO: tabelle ponte e pulizia solo se il file ha ancora truth_id;
# se è già stato pulito, rifarle darebbe KeyError e sovrascriverebbe la tabella ponte
for nome_file, colonna_id, file_ponte, colonna_ponte in [
    ("media.csv", "id_media", "TruthMedia.csv", "MediaId"),
    ("hashtags.csv", "id_hashtag", "TruthHashtag.csv", "HashtagId"),
]:
    with open(cartella / nome_file, encoding="utf-8", newline="") as f:
        ha_truth_id = "truth_id" in csv.DictReader(f).fieldnames

    if not ha_truth_id:
        print(nome_file, "è già stato pulito:", file_ponte, "non viene ricreata")
        continue

    crea_tabella_ponte(
        nome_file,
        file_ponte,
        colonna_id,
        "truth_id",
        colonna_ponte,
        "TruthId"
    )

    pulisci_csv(
        nome_file=nome_file,
        colonna_id=colonna_id,
        colonne_da_rimuovere=["truth_id"]
    )
