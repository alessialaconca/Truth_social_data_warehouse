import csv
from pathlib import Path

cartella1 = Path("ale/punto_4")

def leggi_csv(nome_file):
    percorso = cartella1 / nome_file

    with open(percorso, "r") as file:
        return list(csv.DictReader(file))

events = leggi_csv("events.csv")
hashtags = leggi_csv("hashtags.csv")
media = leggi_csv("media.csv")
quotes = leggi_csv("quotes.csv")
truths = leggi_csv("truths.csv")
urls = leggi_csv("urls.csv")
users = leggi_csv("users.csv")




cartella_progetto = Path.cwd()

if cartella_progetto.name == "ale":
    cartella_progetto = cartella_progetto.parent

cartella2 = cartella_progetto / "ale" / "punto_4"


def crea_tabella_ponte(
    file_input,
    file_output,
    colonna_input_1,
    colonna_input_2,
    colonna_output_1,
    colonna_output_2
):
    with open(
        cartella2 / file_input,
        mode="r",
        encoding="utf-8",
        newline=""
    ) as file_letto:

        lettore = csv.DictReader(file_letto)

        with open(
            cartella2 / file_output,
            mode="w",
            encoding="utf-8",
            newline=""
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
    "urls.csv",
    "TruthURLs.csv",
    "id_ext_url",
    "truth_id",
    "UrlId",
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

crea_tabella_ponte(
    "follows.csv",
    "IsFollowed.csv",
    "follower_id",
    "followed_id",
    "FollowerId",
    "FollowedId"
)

print("Tabelle ponte create nella cartella:", cartella2)


