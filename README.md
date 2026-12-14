# steam-datavis-2026
Analisi visiva e dashboard interattiva del mercato dei videogiochi PC su Steam (2010–2026) — Progetto di Visualizzazione Scientifica (6 CFU).

# L’Anatomia del Gioco Perfetto: Cosa rende davvero un successo un videogioco su Steam? (2010–2026)

Progetto per il corso di **Visualizzazione Scientifica (6 CFU)** — Corso di Laurea in Informatica.

## Obiettivo del lavoro
Analizzare tramite tecniche di visualizzazione scientifica l'evoluzione del mercato dei videogiochi PC su Steam dal 2010 al 2026, esplorando il legame tra modello di business (**Free-to-Play vs Pay-to-Play**), valutazioni degli utenti, tempo di gioco e longevità dei titoli.

## Domande di ricerca
1. **L'esplosione del catalogo:** Come è cresciuto il numero di uscite annuali dal 2010 al 2026 e come è cambiato l'equilibrio tra titoli gratuiti (F2P) e a pagamento?
2. **Prezzo vs Qualità percepita:** Un prezzo di lancio più alto garantisce recensioni migliori o un maggiore coinvolgimento?
3. **Longevità e "Backlog":** Quali generi trattengono i giocatori più a lungo (confronto tra tempo medio e mediano di gioco) e quali presentano maggiore variabilità?
4. **Anomalie e Pattern:** Come si posizionano i titoli più famosi nella matrice *Gradimento × Tempo di gioco* (identificazione di outlier e fenomeni come il *review bombing*)?

## Struttura del Repository
* `data/` — Dataset originali e processati (pulizia e filtraggio tramite `pandas`)
* `notebooks/` — Jupyter Notebook per l'analisi esplorativa e la generazione dei grafici statici
* `dashboard/` — Applicazione web interattiva sviluppata con **Streamlit** e **Plotly**
* `figures/` — Grafici esportati ad alta risoluzione utilizzati nella presentazione

## Tecnologie utilizzate
* **Linguaggio:** Python 3
* **Analisi e Manipolazione Dati:** `pandas`, `numpy`
* **Visualizzazione Statica:** `matplotlib`, `seaborn` (con palette *colorblind-safe*)
* **Dashboard Interattiva:** `streamlit`, `plotly`
