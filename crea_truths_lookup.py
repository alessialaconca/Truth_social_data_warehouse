import pandas as pd

# post conservati (file intermedio gia' creato dal notebook)
tr = pd.read_csv("punto_1/truths_SSIS.csv",
                 usecols=["truth_id", "user_id", "post_datetime_et", "Hashtag", "MediaSizeMB", "truth_url"])
tr = tr.rename(columns={"user_id": "AuthorId", "post_datetime_et": "PostDateTimeET"})
tr["TruthIdFinale"] = tr["truth_id"]

# id originali (prima della rimozione dei duplicati)
orig = pd.read_csv("ProjectData/truths.csv", usecols=["id", "external_id", "url"],
                   dtype={"external_id": "string", "url": "string"}).drop_duplicates("id")
rimossi = orig[~orig["id"].isin(tr["truth_id"])].copy()

# URL salvati male, abbiamo risolto con la stessa correzione della cella 55 del notebook
num = rimossi["url"].str.fullmatch(r"\d+", na=False)
rimossi.loc[num, "url"] = ("https://truthsocial.com/@" + rimossi.loc[num, "external_id"]
                           + "/posts/" + rimossi.loc[num, "url"])

# doppione tolto e post conservato con lo stesso URL 
doppioni = (rimossi[["id", "url"]]
            .merge(tr.drop(columns="truth_id").drop_duplicates("truth_url"),
                   left_on="url", right_on="truth_url")
            .rename(columns={"id": "truth_id"}))

out = pd.concat([tr, doppioni], ignore_index=True)
out = out[["truth_id", "TruthIdFinale", "AuthorId", "PostDateTimeET", "Hashtag", "MediaSizeMB"]]
out["Hashtag"] = out["Hashtag"].fillna("No hashtag")
out["MediaSizeMB"] = out["MediaSizeMB"].fillna(0).round(1)
out = out.astype({"truth_id": "int64", "TruthIdFinale": "int64", "AuthorId": "int64"})

out.to_csv("punto_1/truths_lookup.csv", index=False, lineterminator="\r\n")

