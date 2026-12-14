:::writing{variant="document" id="62841"}
# Project Work PW28 – Segmentazione automatica della clientela

## Università Telematica Pegaso

### Descrizione del progetto

Il progetto riguarda la realizzazione di un sistema di segmentazione automatica della clientela attraverso tecniche di Machine Learning non supervisionato.

L'obiettivo è suddividere i clienti in gruppi omogenei sulla base delle loro caratteristiche e dei loro comportamenti, per individuare segmenti utili alle attività di analisi e gestione della clientela.

### Tecnologie utilizzate

- Python
- Pandas
- Scikit-learn
- Streamlit
- K-Means
- CSV

### Struttura del progetto

- `genera_clienti.py`: genera un dataset simulato di 400 clienti.
- `segmentazione_clienti.py`: esegue la segmentazione utilizzando l'algoritmo K-Means.
- `dashboard.py`: contiene la dashboard interattiva per visualizzare e analizzare i risultati.
- `clienti_simulati.csv`: contiene i dati iniziali dei clienti.
- `clienti_segmentati.csv`: contiene i clienti assegnati ai rispettivi gruppi.
- `confronto_modelli.csv`: contiene i risultati del confronto tra diversi modelli.
- `modello_kmeans.pkl`: contiene il modello K-Means addestrato.
- `scaler.pkl`: contiene lo strumento utilizzato per la standardizzazione dei dati.

### Metodo utilizzato

Per la segmentazione è stato utilizzato l'algoritmo K-Means, impostando un numero di quattro cluster.

Le variabili considerate sono:
- Frequenza delle richieste.
- Importo medio speso.
- Giorni trascorsi dall'ultima richiesta.

La qualità della segmentazione è stata valutata attraverso il coefficiente Silhouette.

### Installazione e avvio

Installare le librerie necessarie:

```bash
pip install pandas scikit-learn streamlit joblib
```

Per avviare la dashboard, aprire il terminale nella cartella del progetto ed eseguire:

```bash
streamlit run dashboard.py
```

### Nota

Il progetto utilizza dati simulati e ha finalità esclusivamente didattiche.

La dashboard consente di esplorare i segmenti individuati, consultare i dati e analizzare i risultati della segmentazione.

:::
