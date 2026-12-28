"""
Uso (dalla radice della repo):  python src/02_games_per_year.py
Richiede: data/clean/games_clean.csv  (prodotto da 01_clean_data.py)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from style import COLORS, set_style

DATA = Path("data/clean/games_clean.csv")
FIG = Path("figures")
FIG.mkdir(exist_ok=True)

# --- dati -------------------------------------------------------------
df = pd.read_csv(DATA, usecols=["appid", "release_year"])
per_year = df.groupby("release_year").size()
print(per_year.to_string())  # tabella di controllo

first_y, last_y = per_year.index[0], per_year.index[-1]
last_n = per_year.iloc[-1]

# --- grafico ----------------------------------------------------------
set_style()
fig, ax = plt.subplots(figsize=(10, 5.5))

ax.plot(per_year.index, per_year.values, color=COLORS["main"],
        linewidth=2.5, marker="o", markersize=5)

# Evidenzia solo l'ultimo anno (un solo colore di enfasi)
ax.scatter([last_y], [last_n], color=COLORS["highlight"], s=110, zorder=5)
ax.annotate(
    f"{last_n:,} giochi nel {last_y}".replace(",", "."),
    xy=(last_y, last_n), xytext=(-12, 8), textcoords="offset points",
    ha="right", color=COLORS["highlight"], fontweight="bold", fontsize=13,
)

ax.set_xticks(per_year.index)
ax.set_xticklabels(per_year.index, rotation=45)
ax.set_ylim(0)
ax.yaxis.set_major_formatter(lambda x, _: f"{int(x):,}".replace(",", "."))
ax.set_xlabel("Anno di uscita")
ax.set_ylabel("Giochi usciti su Steam")
ax.set_title("Ogni anno escono su Steam sempre più giochi")

fig.text(
    0.01, 0.01,
    f"Fonte: Steam Games Dataset (Kaggle), n = {len(df):,} giochi".replace(",", "."),
    fontsize=9, color=COLORS["neutral"],
)
fig.tight_layout(rect=(0, 0.03, 1, 1))

out = FIG / "s02_giochi_per_anno.png"
fig.savefig(out, dpi=200)
fig.savefig(out.with_suffix(".svg"))  # versione vettoriale per le slide
print(f"Salvato: {out}")
