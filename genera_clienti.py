
import pandas as pd
import os
import random
from datetime import date, timedelta

# Rendiamo i risultati riproducibili
random.seed(42)

# Numero di clienti inventati
numero_clienti = 400

categorie = [
    "Bollette",
    "Assistenza",
    "Benvenuto",
    "Soddisfazione cliente"
]

clienti = []

for i in range(1, numero_clienti + 1):
    cliente = {
        "id_cliente": i,
        "frequenza_richieste": random.randint(1, 20),
        "importo_medio_speso": round(random.uniform(20, 250), 2),
        "giorni_ultima_richiesta": random.randint(0, 180),
        "categoria_preferita": random.choice(categorie)
    }

    clienti.append(cliente)

# Creiamo una tabella
df = pd.DataFrame(clienti)

# Salviamo la tabella nella cartella del progetto
percorso_output = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "clienti_simulati.csv"
)

df.to_csv(percorso_output, index=False, encoding="utf-8-sig")

print("Operazione completata!")
print("Numero di clienti creati:", len(df))
print("File creato: clienti_simulati.csv")
print()
print(df.head())
