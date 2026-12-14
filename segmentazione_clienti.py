import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import os

cartella = os.path.dirname(os.path.abspath(__file__))

percorso_iniziali = os.path.join(cartella, "clienti_simulati.csv")
percorso_nuovi = os.path.join(cartella, "nuovi_clienti.csv")

df = pd.read_csv(percorso_iniziali)

if os.path.exists(percorso_nuovi):
    nuovi = pd.read_csv(percorso_nuovi)
    df = pd.concat([df, nuovi], ignore_index=True)
caratteristiche = [
    "frequenza_richieste",
    "importo_medio_speso",
    "giorni_ultima_richiesta"
]

X = df[caratteristiche]

# Normalizzazione dei dati
scaler = StandardScaler()
X_scalato = scaler.fit_transform(X)

# CONFRONTO TRA DIVERSI NUMERI DI GRUPPI
risultati = []

for k in range(2, 6):

    modello_prova = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    gruppi_prova = modello_prova.fit_predict(X_scalato)

    inerzia = modello_prova.inertia_
    silhouette = silhouette_score(X_scalato, gruppi_prova)

    risultati.append({
        "Numero gruppi": k,
        "Inerzia": round(inerzia, 2),
        "Silhouette": round(silhouette, 3)
    })

tabella = pd.DataFrame(risultati)
tabella.to_csv(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "confronto_modelli.csv"),
    index=False,
    encoding="utf-8-sig"
)

print("\nCONFRONTO DEI MODELLI")
print(tabella.to_string(index=False))

# MODELLO FINALE CON 4 GRUPPI
modello = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

df["gruppo"] = modello.fit_predict(X_scalato)
import joblib

cartella_progetto = os.path.dirname(os.path.abspath(__file__))

joblib.dump(modello, os.path.join(cartella_progetto, "modello_kmeans.pkl"))
joblib.dump(scaler, os.path.join(cartella_progetto, "scaler.pkl"))
silhouette_finale = silhouette_score(
    X_scalato,
    df["gruppo"]
)

# Salvataggio dei risultati
percorso_output = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "clienti_segmentati.csv"
)


df.to_csv(
    percorso_output,
    index=False,
    encoding="utf-8-sig"
)

print("\nSEGMENTAZIONE COMPLETATA!")
print("Numero clienti:", len(df))
print("Numero gruppi:", df["gruppo"].nunique())
print("Silhouette finale:", round(silhouette_finale, 3))

print("\nCLIENTI PER GRUPPO")
print(df["gruppo"].value_counts().sort_index())

print("\nPROFILO MEDIO DEI GRUPPI")
print(df.groupby("gruppo")[caratteristiche].mean().round(2))

print("\nRisultati salvati nella cartella del progetto.")