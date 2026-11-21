"""Crea le due tabelle ponte del punto 4 senza usare pandas.

Input: dati definitivi (associazioni ancora riferite ai post).
Output: punto_4_corretto (gli stessi CSV usati per il caricamento).
"""

import csv
from pathlib import Path

progetto = Path(__file__).resolve().parent.parent
origine = progetto / "dati definitivi"
destinazione = progetto / "punto_4_corretto"


def leggi_id_post():
    with (destinazione / "truths.csv").open(newline="", encoding="utf-8-sig") as f:
        return {riga["truth_id"] for riga in csv.DictReader(f)}


def crea_tabella_ponte(file_input, file_output, colonna_id, colonna_output):
    post_validi = leggi_id_post()
    coppie = set()

    with (origine / file_input).open(newline="", encoding="utf-8-sig") as file_letto:
        for riga in csv.DictReader(file_letto):
            primo_id = riga[colonna_id]
            truth_id = riga["truth_id"]
            if primo_id and truth_id in post_validi:
                coppie.add((primo_id, truth_id))

    with (destinazione / file_output).open("w", newline="", encoding="utf-8") as file_scritto:
        scrittore = csv.writer(file_scritto)
        scrittore.writerow([colonna_output, "TruthId"])
        scrittore.writerows(sorted(coppie, key=lambda x: (int(x[0]), int(x[1]))))

    print(file_output, len(coppie), "associazioni")


if __name__ == "__main__":
    crea_tabella_ponte("hashtags_definitivo.csv", "TruthHashtag.csv", "id_hashtag", "HashtagId")
    crea_tabella_ponte("media_definitivo.csv", "TruthMedia.csv", "id_media", "MediaId")
