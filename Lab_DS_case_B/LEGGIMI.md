# Caso B: eventi che puntano a post tolti perché duplicati

Niente viene caricato sul server: i dati del file restano in una **cache** in memoria, solo mentre il pacchetto è in esecuzione.

## Contenuto

| File | Cosa fa |
|---|---|
| `crea_truths_lookup.py` | Crea `punto_1/truths_lookup.csv`, il file temporaneo per SSIS |
| `assignment_7_caso_B/` | Copia del vostro progetto SSIS con le modifiche, con un nome diverso per non sovrascrivere `assignment_7_finale` |

## 1. Generare il file (Python)

Copiate `crea_truths_lookup.py` nella cartella principale del repo (`Lab_DS`) e lanciatelo da lì:

```
python crea_truths_lookup.py
```

Sui nostri dati: 929.526 post conservati + 144.487 doppioni ricollegati = 1.074.013 righe.

| truth_id | TruthIdFinale | AuthorId | PostDateTimeET | Hashtag | MediaSizeMB |
|---|---|---|---|---|---|
| id cercato dall'evento (post conservato **o** doppione tolto) | id del post conservato | autore | orario del post in ET | hashtag | MB |

## 2. Aprire il progetto

Copiate la cartella `assignment_7_caso_B` accanto ad `assignment_7_finale`, poi doppio clic su `assignment_7_caso_B.dtproj`.
Le password delle connessioni sono cifrate con l'utente Windows che ha creato il progetto: se non si collega al server, riscrivetela nelle connessioni OLE DB.

Flusso di controllo già pronto:

```
[Data Flow Task]  →  [Appoggio]  →  [Attività Flusso di dati]
 truths + users       file → cache   eventi
 (DISABILITATO)
```

## 3. Da completare a mano: la cache (2 componenti)

### a) Flusso "Appoggio"

Dentro c'è già `Origine file lookup`, che legge `truths_lookup.csv` con i tipi già impostati.

1. Trascinate una **Trasformazione cache** e collegatela all'Origine file lookup.
2. Doppio clic → **Gestione connessione cache: Nuovo…** → nome `Cache_Truths`, **non** spuntare "Usa cache file".
3. Scheda **Colonne** della gestione connessione cache: le sei colonne vengono proposte da sole. Mettete **Posizione indice = 1** su `truth_id`, e lasciate 0 sulle altre. OK.
4. Scheda **Mapping** della Trasformazione cache: collegate ogni colonna con quella dello stesso nome. OK.

### b) Flusso eventi → "Ricerca post"

La Ricerca è già collegata e ha le colonne di uscita giuste, ma è impostata su OLE DB. Per passarla alla cache:

1. Doppio clic su **Ricerca post** → **Generale**: Tipo di connessione = **Gestione connessione cache**. Righe senza corrispondenza = **Ignora errore**.
2. **Connessione**: `Cache_Truths`.
3. **Colonne**: collegate `Copy of truth_id` → `truth_id` e spuntate `TruthIdFinale`, `AuthorId`, `PostDateTimeET`, `Hashtag`, `MediaSizeMB`. OK.
4. Se la **Colonna derivata truth_id** mostra un errore dopo la modifica, apritela e confermate con OK: si riallinea da sola.

## 4. Cosa fa il flusso eventi

```
Origine OLE DB → Conversione dati → Ricerca post → Colonna derivata truth_id
```

| Componente | Cosa fa |
|---|---|
| Conversione dati | `truth_id` → `Copy of truth_id` (DT_I8); **nuovo**: `event_type` → `EventType` (DT_STR 3), perché sul server è di tipo testo |
| Ricerca post | Cerca `Copy of truth_id` nella cache e restituisce `TruthIdFinale`, `AuthorId`, `PostDateTimeET`, `Hashtag`, `MediaSizeMB` |
| Colonna derivata truth_id | `TruthIdCorretto` = `ISNULL(TruthIdFinale) ? [Copy of truth_id] : TruthIdFinale` |

- Evento su un **post conservato** → mantiene il suo id.
- Evento su un **doppione tolto** → prende l'id del post conservato.
- Evento su un **post che non esiste** → mantiene l'id originale, come avete deciso.

Nei passaggi successivi usate `TruthIdCorretto` come `TruthId` di `Events_IS`.

## Note

- Il layout grafico è stato azzerato: alla prima apertura Visual Studio ridispone i componenti da solo.
- La cache esiste solo durante l'esecuzione del pacchetto, quindi "Appoggio" deve girare **prima** del flusso eventi (il collegamento c'è già).
- Il flusso eventi finisce con la Colonna derivata: la destinazione `Events_IS` va aggiunta con i passaggi successivi.
- Per una prova veloce, nell'Origine OLE DB mettete temporaneamente `SELECT TOP 100000 * FROM events`.
