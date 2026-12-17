
import pandas as pd
import os
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Cartella in cui si trova questo script
cartella = os.path.dirname(os.path.abspath(__file__))

# Lettura del dataset iniziale
df = pd.read_csv(os.path.join(cartella, "clienti_simulati.csv"))

caratteristiche = [
    "frequenza_richieste",
    "importo_medio_speso",
    "giorni_ultima_richiesta"
]

X = df[caratteristiche]

# Normalizzazione dei dati
scaler = StandardScaler()
X_scalato = scaler.fit_transform(X)

# Confronto tra diversi numeri di gruppi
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
    os.path.join(cartella, "confronto_modelli.csv"),
    index=False,
    encoding="utf-8-sig"
)

print("\nCONFRONTO DEI MODELLI")
print(tabella.to_string(index=False))

# Modello finale con 4 gruppi
modello = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

df["gruppo"] = modello.fit_predict(X_scalato)

# Salvataggio del modello e dello scaler
joblib.dump(modello, os.path.join(cartella, "modello_kmeans.pkl"))
joblib.dump(scaler, os.path.join(cartella, "scaler.pkl"))

silhouette_finale = silhouette_score(
    X_scalato,
    df["gruppo"]
)

# Salvataggio del dataset segmentato
df.to_csv(
    os.path.join(cartella, "clienti_segmentati.csv"),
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
