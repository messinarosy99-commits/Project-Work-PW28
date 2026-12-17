import streamlit as st
import pandas as pd
import os
import joblib
# ==========================================
# CONFIGURAZIONE
# ==========================================

st.set_page_config(
    page_title="Customer Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PALETTE E STILE
# ==========================================

st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: #E5EDF7;
}
[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stSidebar"] {
    background: #111C30;
    border-right: 1px solid #263852;
}
[data-testid="stSidebar"] * {
    color: #DCE8F7;
}
h1, h2, h3 {
    color: #F4F8FF !important;
}
p, label {
    color: #B8C7DA;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.metric-card {
    background: linear-gradient(145deg, #192A43, #142238);
    border: 1px solid #294563;
    border-radius: 14px;
    padding: 22px;
    min-height: 125px;
}
.metric-label {
    color: #9FB4CE;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.metric-value {
    color: #38BDF8;
    font-size: 30px;
    font-weight: 700;
    margin-top: 12px;
}
.panel {
    background: #142238;
    border: 1px solid #294563;
    border-radius: 14px;
    padding: 20px;
}
.header-box {
    background: linear-gradient(110deg, #172D4B, #153B59);
    border: 1px solid #315574;
    border-radius: 16px;
    padding: 28px;
    margin-bottom: 25px;
}
.header-subtitle {
    color: #B7D3E9;
    font-size: 14px;
}
.section-label {
    color: #38BDF8;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 2px;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #294563;
    border-radius: 10px;
}
.stSelectbox > div > div {
    background-color: #172A43;
}
hr {
    border-color: #294563;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# CARICAMENTO DATI
# ==========================================

file = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "clienti_segmentati.csv"
)

if not os.path.exists(file):
    st.error("File clienti_segmentati.csv non trovato.")
    st.info("Verifica che il file sia presente nella cartella del progetto.")
    st.stop()
df = pd.read_csv(file)

# ==========================================
# CONTROLLO DATI
# ==========================================

colonne_richieste = [
    "gruppo",
    "frequenza_richieste",
    "importo_medio_speso",
    "giorni_ultima_richiesta",
    "categoria_preferita"
]

mancanti = [c for c in colonne_richieste if c not in df.columns]

if mancanti:
    st.error(f"Colonne mancanti nel CSV: {mancanti}")
    st.stop()

# ==========================================
# MENU LATERALE
# ==========================================

st.sidebar.markdown("## 📊 CUSTOMER")
st.sidebar.markdown("### ANALYTICS")
st.sidebar.caption("Piattaforma di analisi clienti")
st.sidebar.divider()

pagina = st.sidebar.radio(
    "NAVIGAZIONE",
   ["🏠 Panoramica", "👥 Segmenti clienti", "📋 Esplora dati", "📊 Qualità della segmentazione", "🧑‍💻 Nuovo cliente"]
)

st.sidebar.divider()
st.sidebar.markdown("**PROJECT WORK**")
st.sidebar.caption("PW 28 - Università Telematica Pegaso")
st.sidebar.caption("Machine Learning e K-Means")

# ==========================================
# INTESTAZIONE
# ==========================================

st.markdown("""
<div class="header-box">
    <div class="section-label">CUSTOMER INTELLIGENCE PLATFORM</div>
    <h1>Customer Analytics</h1>
    <div class="header-subtitle">
        Sistema di segmentazione automatica della clientela
        attraverso tecniche di Machine Learning.
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# KPI PRINCIPALI
# ==========================================

numero_clienti = len(df)
numero_gruppi = df["gruppo"].nunique()

def crea_card(titolo, valore):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{titolo}</div>
        <div class="metric-value">{valore}</div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# PAGINA PANORAMICA
# ==========================================

if pagina == "🏠 Panoramica":
    st.markdown("### Panoramica generale")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        crea_card("Clienti analizzati", f"{numero_clienti}")
    with c2:
        crea_card("Gruppi individuati", f"{numero_gruppi}")
    with c3:
        crea_card("Indice silhouette", "0,281")
    with c4:
        crea_card("Categorie servizi", f"{df['categoria_preferita'].nunique()}")

    st.write("")
    st.markdown("### Distribuzione della clientela")

    col1, col2 = st.columns(2)
    clienti_gruppo = df["gruppo"].value_counts().sort_index()

    with col1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("#### Clienti per gruppo")
        st.bar_chart(clienti_gruppo)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("#### Preferenze dei clienti")
        categorie = df["categoria_preferita"].value_counts()
        st.bar_chart(categorie)
        st.markdown('</div>', unsafe_allow_html=True)

    st.write("")
    st.markdown("### Riepilogo dei gruppi")

    riepilogo = df["gruppo"].value_counts().sort_index()
    colonne = st.columns(4)

    for i, (gruppo, totale) in enumerate(riepilogo.items()):
        with colonne[i]:
            crea_card(f"Clienti Gruppo {gruppo}", str(totale))

    st.write("")
    st.markdown("### Profilo medio dei segmenti")

    medie = df.groupby("gruppo")[
        ["frequenza_richieste", "importo_medio_speso", "giorni_ultima_richiesta"]
    ].mean().round(2)

    st.dataframe(medie, use_container_width=True)
    st.write("")
    st.markdown("### Confronto della spesa media tra i gruppi")

    spesa_gruppi = df.groupby("gruppo")[
        "importo_medio_speso"
    ].mean().round(2)

    st.bar_chart(spesa_gruppi)

    st.caption(
        "Il grafico confronta l'importo medio speso "
        "dai clienti appartenenti a ciascun gruppo."
    )
    st.write("")
    st.markdown("### Distribuzione visiva dei gruppi")

    grafico = df[[
        "frequenza_richieste",
        "importo_medio_speso",
        "gruppo"
    ]].copy()

    grafico["gruppo"] = grafico["gruppo"].astype(str)

    st.scatter_chart(
        grafico,
        x="frequenza_richieste",
        y="importo_medio_speso",
        color="gruppo",
        size=100
    )

    st.caption(
        "Ogni punto rappresenta un cliente. "
        "La posizione dipende dalla frequenza delle richieste "
        "e dall'importo medio speso. I colori identificano i gruppi."
    )
# ==========================================
# PAGINA SEGMENTI
# ==========================================

elif pagina == "👥 Segmenti clienti":
    st.markdown("### Analisi dei segmenti")

    gruppi = sorted(df["gruppo"].unique())
    gruppo_scelto = st.selectbox(
        "Seleziona il segmento da analizzare",
        gruppi
    )

    clienti = df[df["gruppo"] == gruppo_scelto]

    profili = {
        0: {
            "nome": "Clienti frequenti ma inattivi",
            "descrizione": "Clienti che effettuano molte richieste, ma non contattano l'azienda da parecchio tempo.",
            "campagna": "Riattivazione e verifica della soddisfazione."
        },
        1: {
            "nome": "Clienti frequenti e recenti",
            "descrizione": "Clienti attivi che hanno contattato recentemente il servizio.",
            "campagna": "Soddisfazione cliente e fidelizzazione."
        },
        2: {
            "nome": "Clienti con spesa elevata",
            "descrizione": "Clienti con un importo medio di spesa particolarmente alto.",
            "campagna": "Assistenza personalizzata e verifica della soddisfazione."
        },
        3: {
            "nome": "Clienti occasionali",
            "descrizione": "Clienti con poche richieste e una spesa media contenuta.",
            "campagna": "Contatto informativo e assistenza."
        }
    }

    profilo = profili[int(gruppo_scelto)]

    st.markdown("#### Profilo del segmento")
    st.subheader(profilo["nome"])
    st.write(profilo["descrizione"])
    st.info(f"Campagna consigliata: {profilo['campagna']}")

    st.write("")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        crea_card("Numero clienti", len(clienti))
    with c2:
        crea_card("Spesa media", f"{clienti['importo_medio_speso'].mean():.2f} €")
    with c3:
        crea_card("Frequenza media", f"{clienti['frequenza_richieste'].mean():.1f}")
    with c4:
        crea_card("Giorni medi", f"{clienti['giorni_ultima_richiesta'].mean():.1f}")

    st.write("")
    st.markdown("#### Caratteristiche del segmento")

    caratteristiche = clienti[
        ["frequenza_richieste", "importo_medio_speso", "giorni_ultima_richiesta"]
    ].mean().round(2)

    st.dataframe(
        caratteristiche.rename("Valore medio").to_frame(),
        use_container_width=True
    )

    st.markdown("#### Categorie preferite")
    st.bar_chart(clienti["categoria_preferita"].value_counts())

    st.markdown("#### Clienti appartenenti al segmento")
    st.dataframe(clienti, use_container_width=True)
# ==========================================
# PAGINA ESPLORAZIONE DATI
# ==========================================

elif pagina == "📋 Esplora dati":
    st.markdown("### Esplorazione del database")
    st.write(
        "Consulta i dati simulati e filtra i clienti "
        "in base al gruppo e alla categoria di servizio."
    )

    st.markdown("#### Filtra i clienti")

    col1, col2 = st.columns(2)

    with col1:
        gruppi = sorted(df["gruppo"].unique())
        filtro = st.multiselect(
            "Filtra per gruppo",
            options=gruppi,
            default=gruppi
        )

    with col2:
        categorie = sorted(df["categoria_preferita"].unique())
        filtro_categoria = st.multiselect(
            "Filtra per categoria",
            options=categorie,
            default=categorie
        )

    dati_filtrati = df[
        (df["gruppo"].isin(filtro)) &
        (df["categoria_preferita"].isin(filtro_categoria))
    ]

    st.metric("Clienti visualizzati", len(dati_filtrati))
    st.markdown("#### Distribuzione per categoria")

    conteggio_categorie = dati_filtrati[
        "categoria_preferita"
    ].value_counts()

    st.bar_chart(conteggio_categorie)
    st.dataframe(
        dati_filtrati,
        use_container_width=True,
        hide_index=True
    )

    csv = dati_filtrati.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        "⬇️ Scarica i dati CSV",
        data=csv,
        file_name="clienti_filtrati.csv",
        mime="text/csv"
    )

if pagina == "📊 Qualità della segmentazione":
    st.markdown("### Qualità della segmentazione")
    st.write("Confronto tra diversi numeri di gruppi per valutare il modello K-Means.")

    percorso_confronto = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "confronto_modelli.csv"
    )

    confronto = pd.read_csv(percorso_confronto)
    st.markdown("#### Confronto dei modelli")
    st.dataframe(confronto, use_container_width=True, hide_index=True)

    st.markdown("#### Indice Silhouette")
    st.line_chart(
        confronto.set_index("Numero gruppi")["Silhouette"]
    )

    st.markdown("#### Inerzia")
    st.line_chart(
        confronto.set_index("Numero gruppi")["Inerzia"]
    )

    st.info(
        "Abbiamo scelto 4 gruppi con un indice Silhouette di 0,281. "
        "Il modello a 5 gruppi raggiunge 0,289, ma la differenza è contenuta. "
        "Quattro gruppi offrono una segmentazione più semplice da interpretare."
    )
# ==========================================
elif pagina == "🧑‍💻 Nuovo cliente":

    st.markdown("### Assegna un nuovo cliente")
    st.write("Inserisci i dati del cliente per individuare il suo segmento.")

    frequenza = st.number_input(
        "Frequenza richieste",
        min_value=1,
        max_value=20,
        value=5
    )

    importo = st.number_input(
        "Importo medio speso (€)",
        min_value=20.0,
        max_value=250.0,
        value=100.0
    )

    giorni = st.number_input(
        "Giorni dall'ultima richiesta",
        min_value=0,
        max_value=180,
        value=30
    )
    categoria = st.selectbox(
    "Categoria preferita",
    [
        "Bollette",
        "Assistenza",
        "Benvenuto",
        "Soddisfazione cliente"
    ]
)
    if st.button("Assegna segmento"):

        modello = joblib.load(
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "modello_kmeans.pkl"
            )
        )
        scaler = joblib.load(
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "scaler.pkl"
            )
        )

        nuovo_cliente = pd.DataFrame(
            [[frequenza, importo, giorni]],
            columns=[
                "frequenza_richieste",
                "importo_medio_speso",
                "giorni_ultima_richiesta"
            ]
        )

        nuovo_scalato = scaler.transform(nuovo_cliente)
        gruppo = modello.predict(nuovo_scalato)[0]

        st.success(f"Il nuovo cliente appartiene al Gruppo {gruppo}")
        descrizioni = {
            0: "Cliente frequente, ma inattivo da molto tempo.",
            1: "Cliente molto attivo, con richieste frequenti.",
            2: "Cliente con una spesa media elevata.",
            3: "Cliente occasionale, con una spesa contenuta."
        }

        st.info(descrizioni[gruppo])
        nuovo_record = {
            "gruppo": int(gruppo),
            "frequenza_richieste": frequenza,
            "importo_medio_speso": importo,
            "giorni_ultima_richiesta": giorni,
            "categoria_preferita": categoria
        }

        if "id_cliente" in df.columns:
            nuovo_record["id_cliente"] = int(df["id_cliente"].max()) + 1

        nuovo_df = pd.DataFrame([nuovo_record])
        nuovo_df = nuovo_df.reindex(columns=df.columns)

        df = pd.concat([df, nuovo_df], ignore_index=True)
        df = pd.concat([df, nuovo_df], ignore_index=True)

        df.to_csv(
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "clienti_segmentati.csv"
            ),
            index=False,
            encoding="utf-8-sig"
        )

        st.success("Nuovo cliente salvato correttamente!")
# PIEDE PAGINA
# ==========================================

st.divider()
st.caption(
    "CUSTOMER ANALYTICS | Project Work PW 28 | "
    "Università Telematica Pegaso"
)
st.caption("Prototipo dimostrativo realizzato con Python e Streamlit.")
