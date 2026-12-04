"""
Crea punto_1/truths_lookup.csv, il file temporaneo che SSIS usa per collegare
ogni evento al suo post (caso B: eventi che puntano a post tolti perche' duplicati).

Per ogni riga:
  truth_id        id cercato dagli eventi (post conservato OPPURE doppione tolto)
  TruthIdFinale   id del post conservato da scrivere in Events_IS
  AuthorId, PostDateTimeET, Hashtag, MediaSizeMB  dati del post conservato

Da lanciare dalla cartella principale del repo (Lab_DS).
"""
import pandas as pd

# post conservati (file intermedio gia' creato dal notebook)
tr = pd.read_csv("C:/Users/Riccardo/Documents/GitHub/Lab_DS/punto_1/truths_SSIS.csv",
                 usecols=["truth_id", "user_id", "post_datetime_et", "Hashtag", "MediaSizeMB", "truth_url", "is_retruth"])
tr = tr.rename(columns={"user_id": "AuthorId", "post_datetime_et": "PostDateTimeET"})
tr["TruthIdFinale"] = tr["truth_id"]

# id originali (prima della rimozione dei duplicati)
orig = pd.read_csv("C:/Users/Riccardo/Documents/GitHub/Lab_DS/ProjectData/truths.csv", usecols=["id", "external_id", "url"],
                   dtype={"external_id": "string", "url": "string"}).drop_duplicates("id")
rimossi = orig[~orig["id"].isin(tr["truth_id"])].copy()

# URL salvati male (solo numero): stessa correzione della cella 55 del notebook
num = rimossi["url"].str.fullmatch(r"\d+", na=False)
rimossi.loc[num, "url"] = ("https://truthsocial.com/@" + rimossi.loc[num, "external_id"]
                           + "/posts/" + rimossi.loc[num, "url"])

# doppione tolto -> post conservato con lo stesso URL (prende i dati di quel post)
doppioni = (rimossi[["id", "url"]]
            .merge(tr.drop(columns="truth_id").drop_duplicates("truth_url"),
                   left_on="url", right_on="truth_url")
            .rename(columns={"id": "truth_id"}))

out = pd.concat([tr, doppioni], ignore_index=True)
out = out[["truth_id", "TruthIdFinale", "AuthorId", "PostDateTimeET", "Hashtag", "MediaSizeMB", "is_retruth"]]
out["Hashtag"] = out["Hashtag"].fillna("No hashtag")
out["MediaSizeMB"] = out["MediaSizeMB"].fillna(0).round(1)
out = out.astype({"truth_id": "int64", "TruthIdFinale": "int64", "AuthorId": "int64", "is_retruth": "int64"})

assert out["truth_id"].is_unique, "truth_id duplicati nel file di lookup"
out.to_csv("C:/Users/Riccardo/Documents/GitHub/Lab_DS/punto_1/truths_lookup.csv", index=False, lineterminator="\r\n")

print("post conservati:", len(tr))
print("doppioni tolti ricollegati:", len(doppioni), "su", len(rimossi))
print("righe totali in truths_lookup.csv:", len(out))
