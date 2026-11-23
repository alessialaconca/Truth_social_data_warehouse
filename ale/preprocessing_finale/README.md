# Preprocessing e caricamento – punti 1-6 delle guidelines

Tutti i percorsi sono relativi: i notebook vanno aperti da questa cartella
(`ale/preprocessing_finale`). I dati intermedi vanno in `dati definitivi`,
i CSV del data warehouse in `punto_4_corretto`.

| Ordine | File | Punto | Input → Output |
|---|---|---|---|
| 0 | `00_conversione_arff.ipynb` | 1 | `additional_truths.arff` → `ale/file_convertito.csv` |
| 1 | `01_pulizia_post_utenti.ipynb` | 1 | `truths.csv` + ARFF, `users.xml` → `truth_definitivo.csv`, `users_definitivo.csv` |
| 2 | `02_eventi.ipynb` | 1 | `subsample_events.xml` → `events_definitivo.csv` |
| 3 | `03_categorie.ipynb` | 2 | `truth_definitivo.csv` → `truth_definitivo_con_categorie.csv` |
| 4 | `04_imputazione_trump.ipynb` | 1 | `..._con_categorie.csv` → `truth_imputato.csv` |
| – | `punto3_schema.sql` | 3 | schema del DW (copia di `Ryk/Creazione_Tabelle2.sql`) |
| 5 | `punto4_crea_csv.py` | 4 | `dati definitivi` → 8 CSV in `punto_4_corretto` (solo libreria standard) |
| 6 | `punto5_carica_db.py` | 5 | CSV → tabelle `*_python` del database |
| 7 | `punto6_scarica_eventi.py` | 6 | 6% di `events` del server → `assignment_6.json` |

## Scelte principali

**Punto 1 – pulizia**
- Duplicati: stesso `id`, stesso `url`, stesso (`author`, `external_id`) tra dataset e ARFF.
- URL salvati come solo numero → ricostruiti; `external_id` ricavato dall'URL.
- Data e ora del post ricavate dallo Snowflake (`external_id // 2^16` = millisecondi UTC), poi ora di New York.
- `is_retruth` mancante dedotto da "RT" nei post di Trump; `truth_retruthed`: -1 = non repost, 0 = repost di post sconosciuto.
- 6 autori assenti da `users.xml` aggiunti; autori mancanti recuperati dallo username nell'URL.
- Data account ridotta ad anno-mese; 1969 (data zero) → 2022-02.
- Eventi ricollegati ai post giusti (caso A: usano l'`external_id`; caso B: usano l'id di una copia eliminata).
- Eventi CR: orario preso dallo Snowflake del post.
- Post di Trump con conteggi sotto il 10° percentile o mancanti: stimati con una Random Forest.

**Punto 2 – categorie:** BERTopic su 50.000 post, riduzione degli outlier, nomi dei topic assegnati a mano, poi ogni post va al topic con cui condivide più parole (c-TF-IDF). BERTopic non è deterministico: se si riaddestra, i nomi dei topic vanno ricontrollati.

**Punto 4:** per ogni tabella si tengono solo le colonne dello schema; `EventDates` ricavata dalle date degli eventi; l'autore dell'evento è chi ha fatto il CR del post (altrimenti l'autore del post); dimensione dei media stimata dal formato (JPG 0.4 MB, PNG 2 MB, GIF 10 MB).

**Punto 5:** `fast_executemany` e inserimenti a blocchi di 50.000 righe. Le tabelle vengono svuotate prima di ricaricarle; l'utente fittizio `-1` viene reinserito.

**Punto 6:** `SELECT TOP 6 PERCENT * FROM events`, salvato in JSON.

## Note
- I punti 4, 5 e 6 usano solo la libreria standard (più `pyodbc` per il database), come chiesto dalle guidelines.
- Le versioni precedenti dei notebook sono in `_versione_precedente/` (anche nella cronologia di git).
- Non sono qui i notebook che hanno prodotto `media_definitivo.csv` e `hashtags_definitivo.csv`
  (`ale/follows_media_corretto.ipynb`, `Ryk/R_DS.ipynb`).
