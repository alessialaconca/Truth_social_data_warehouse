# Preprocessing fino al punto 4

Questa cartella riordina il lavoro gia' presente in `ale` e collega i notebook ai
file esistenti. Non contiene copie dei CSV.

0. `00_conversione_arff.ipynb`: converte il file ARFF nel CSV esistente
   `ale/file_arrf_convertito.csv`, usando il codice di `ale/arff.ipynb`.
1. `01_pulizia_e_controlli.ipynb`: dati originali, ARFF gia' convertito in
   `ale/file_arrf_convertito.csv`, pulizia di post e utenti, verifiche.
   Deriva da `ale/data_prep_corretto.ipynb`.
2. `02_eventi.ipynb`: campione eventi, riconciliazione dei post e orario Eastern.
   Deriva da `ale/events.ipynb`. La creazione di `is_daytime` e' stata omessa.
3. `03_categorie.ipynb`: classificazione dei post e nomi dei gruppi.
   Deriva da `ale/cluster.ipynb` e richiede le sue librerie di modellazione.
4. `04_rifinitura_csv.ipynb`: le celle originali della rifinitura finale,
   tratte da `punto_4_corretto/data_prep_punto4_corretto.ipynb` e collegate
   ai CSV esistenti.
5. `04_schema_e_csv.ipynb`: schema del punto 3 e verifica dei CSV del punto 4.
6. `crea_tabelle_ponte.py`: riproduce `TruthHashtag.csv` e `TruthMedia.csv`
   usando soltanto la libreria standard Python. Legge le associazioni da
   `dati definitivi` e scrive nei file esistenti di `punto_4_corretto`.

Lo schema SQL di riferimento e' `Ryk/Creazione_Tabelle2.sql`.
Il punto 4 delle guidelines vieta i pacchetti simili a pandas. La rifinitura
storica in `04_rifinitura_csv.ipynb` usa pandas: non va presentata da sola
come implementazione conforme del punto 4. Lo script delle tabelle ponte
usa solo la libreria standard.

Le celle di salvataggio dei notebook 00-03 aggiornano i CSV intermedi nella
cartella `dati definitivi` quando vengono eseguite. La rifinitura aggiorna
i sei CSV finali; `04_schema_e_csv.ipynb` li legge soltanto. Eseguire
`crea_tabelle_ponte.py` aggiorna le due tabelle ponte esistenti.
