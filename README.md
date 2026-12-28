# steam-datavis-2026

# L’Anatomia del Gioco Perfetto: Cosa rende davvero un successo un videogioco su Steam? (2010–2026)

## Obiettivi del progetto
Analizzare tramite tecniche di visualizzazione scientifica l'evoluzione del mercato dei videogiochi PC su Steam dal 2010 al 2026, esplorando diversi aspetti come il legame tra modello di business (free-to-play vs pay-to-play), valutazioni degli utenti, tempo di gioco e longevità dei titoli.

## Aspetti analizzati 
1. **L'esplosione del catalogo:** come è cresciuto il numero di uscite annuali dal 2010 al 2026 e come è cambiato l'equilibrio tra titoli gratuiti e quelli a pagamento?
2. **Prezzo vs Qualità percepita:** un prezzo di lancio più alto garantisce recensioni migliori o una playerbase più grande?
3. **Longevità:** quali generi trattengono i giocatori più a lungo (confronto tra tempo medio e mediano di gioco) e quali presentano maggiore variabilità?
4. **Anomalie e pattern:** come si posizionano i titoli più famosi nella matrice *Gradimento × Tempo di gioco* (identificazione di outlier e fenomeni come il review bombing)?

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
