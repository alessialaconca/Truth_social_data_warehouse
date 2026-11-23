"""Punto 4: divide i dati puliti in un CSV per ogni tabella del data warehouse.

Usa solo la libreria standard di Python (le guidelines vietano pandas).
Input:  cartella "dati definitivi" (output dei notebook 01-04).
Output: cartella "punto_4_corretto" (CSV usati nei punti 5 e 7).
"""

import csv
from pathlib import Path

PROGETTO = Path(__file__).resolve().parent.parent.parent   # cartella lab_ds
INPUT = PROGETTO / "dati definitivi"
OUTPUT = PROGETTO / "punto_4_corretto"

csv.field_size_limit(10**9)   # alcuni testi dei post sono molto lunghi

STAGIONI = {12: "Winter", 1: "Winter", 2: "Winter",
            3: "Spring", 4: "Spring", 5: "Spring",
            6: "Summer", 7: "Summer", 8: "Summer",
            9: "Autumn", 10: "Autumn", 11: "Autumn"}

DIMENSIONE_MB = {"JPG": 0.4, "PNG": 2.0, "GIF": 10.0}   # stime delle guidelines


def leggi(nome_file):
    """Restituisce le righe di un CSV come dizionari."""
    with open(INPUT / nome_file, newline="", encoding="utf-8") as f:
        yield from csv.DictReader(f)


def scrivi(nome_file, intestazione, righe):
    with open(OUTPUT / nome_file, "w", newline="", encoding="utf-8") as f:
        scrittore = csv.writer(f)
        scrittore.writerow(intestazione)
        scrittore.writerows(righe)
    print(f"{nome_file}: {len(righe)} righe")


def intero(valore):
    """'886.0' -> '886'; il valore vuoto resta vuoto."""
    return "" if valore == "" else str(int(float(valore)))


# ---------- Users ----------
users = []
for r in leggi("users_definitivo.csv"):
    follower = intero(r["follower_count"])
    if follower == "-1":            # -1 era un segnaposto per "sconosciuto"
        follower = ""
    users.append([r["id_user"], r["username"], follower])
scrivi("users.csv", ["id_user", "username", "follower_count"], users)


# ---------- Truths ----------
truths = []
autore_del_post = {}     # truth_id -> autore, serve per gli eventi
for r in leggi("truth_imputato.csv"):
    truth_id = r["id"]
    autore_del_post[truth_id] = intero(r["author"])

    retruthed = intero(r["truth_retruthed"])
    if retruthed == "0":            # repost di un post sconosciuto
        retruthed = ""

    # Post originale: se e' un repost e' il post ripubblicato, altrimenti se stesso
    if r["is_retruth"] == "True":
        originale = retruthed
    else:
        originale = truth_id

    truths.append([truth_id, r["is_retruth"], r["is_reply"],
                   intero(r["like_count"]), intero(r["retruth_count"]),
                   intero(r["reply_count"]), retruthed, r["cluster_name"], originale])
scrivi("truths.csv",
       ["truth_id", "is_retruth", "is_reply", "like_count", "retruth_count",
        "reply_count", "truth_retruthed", "category", "OriginalTruthId"],
       truths)


# ---------- Events e EventDates ----------
eventi_letti = list(leggi("events_definitivo.csv"))

# L'autore del post e' chi ha fatto l'evento CR (creazione);
# se il CR non e' nel campione si usa l'autore della tabella truths.
autore_da_cr = {}
for r in eventi_letti:
    if r["event_type"] == "CR":
        autore_da_cr.setdefault(r["truth_id"], r["user_id"])

events = []
date = {}
for r in eventi_letti:
    data_ora = r["event_datetime_et"]          # es. 2022-06-06 20:58:29-04:00
    anno, mese, giorno = int(data_ora[0:4]), int(data_ora[5:7]), int(data_ora[8:10])
    date_id = f"{anno}{mese:02d}{giorno:02d}"
    date[date_id] = [date_id, f"{anno}{mese:02d}", giorno, mese, STAGIONI[mese], anno]

    autore = autore_da_cr.get(r["truth_id"]) or autore_del_post.get(r["truth_id"], "")
    events.append([r["event_id"], r["event_type"], r["truth_id"], r["user_id"],
                   date_id, data_ora[11:19], autore])
scrivi("events.csv",
       ["event_id", "event_type", "truth_id", "user_id", "DateId", "EventTime", "author"],
       events)
scrivi("EventDates.csv",
       ["DateId", "MonthId", "EventDay", "EventMonth", "EventSeason", "EventYear"],
       [date[k] for k in sorted(date)])


# ---------- Hashtags e Media con le tabelle ponte ----------
def dimensione_e_ponte(file_input, colonna_id, crea_riga):
    """Tiene una riga per ogni id e le coppie (id, post) dei soli post presenti."""
    righe, coppie = {}, set()
    for r in leggi(file_input):
        if r["truth_id"] in autore_del_post:
            righe.setdefault(r[colonna_id], crea_riga(r))
            coppie.add((int(r[colonna_id]), int(r["truth_id"])))
    tabella = [righe[k] for k in sorted(righe, key=int)]
    return tabella, sorted(coppie)


def riga_hashtag(r):
    first_seen = r["first_seen"][:7].replace("-", "")   # 2022-09-14 ... -> 202209
    return [r["id_hashtag"], first_seen, r["hashtag"]]


def riga_media(r):
    formato = r["formato"].upper().replace("JPEG", "JPG") or "PNG"
    return [r["id_media"], formato, DIMENSIONE_MB.get(formato, 2.0)]


hashtags, truth_hashtag = dimensione_e_ponte("hashtags_definitivo.csv", "id_hashtag", riga_hashtag)
scrivi("hashtags.csv", ["id_hashtag", "first_seen", "hashtag"], hashtags)
scrivi("TruthHashtag.csv", ["HashtagId", "TruthId"], truth_hashtag)

media, truth_media = dimensione_e_ponte("media_definitivo.csv", "id_media", riga_media)
scrivi("media.csv", ["id_media", "formato", "dimensione_mb"], media)
scrivi("TruthMedia.csv", ["MediaId", "TruthId"], truth_media)
