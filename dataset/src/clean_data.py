"""
01_clean_data.py
Carica il dataset "Steam Games Dataset" (Kaggle, fronkongames), lo pulisce,
crea le variabili derivate e la definizione di successo.

Struttura cartelle attesa:
    data/raw/games.csv        <- file scaricato da Kaggle
    data/clean/               <- output (creato in automatico)
    figures/                  <- figure (create in automatico)
    style.py                  <- palette e stile comuni

Uso:  python 01_clean_data.py
"""
import ast
from pathlib import Path

import numpy as np
import pandas as pd

from style import COLORS, set_style

# ----------------------------------------------------------------------
# PARAMETRI (modificateli qui, e solo qui, e documentateli nelle slide)
# ----------------------------------------------------------------------
RAW = Path("data/raw/games.csv")
OUT = Path("data/clean/games_clean.csv")
FIG = Path("figures")

FIRST_YEAR = 2008          # prima dell'esplosione di Steam i dati sono pochi
MIN_REVIEWS = 50           # sotto questa soglia la % di recensioni positive e' inaffidabile
SUCCESS_OWNERS = 100_000   # soglia proprietari (limite inferiore del bucket SteamSpy)
SUCCESS_RATIO = 0.80       # soglia % recensioni positive

# Nomi colonne della versione "classica" del dataset (40 colonne).
# Alcune versioni hanno l'header rovinato ("DiscountDLC count"): in quel caso
# usiamo questi nomi al posto dell'header del file.
COLS = [
    "AppID", "Name", "Release date", "Estimated owners", "Peak CCU",
    "Required age", "Price", "Discount", "DLC count", "About the game",
    "Supported languages", "Full audio languages", "Reviews", "Header image",
    "Website", "Support url", "Support email", "Windows", "Mac", "Linux",
    "Metacritic score", "Metacritic url", "User score", "Positive", "Negative",
    "Score rank", "Achievements", "Recommendations", "Notes",
    "Average playtime forever", "Average playtime two weeks",
    "Median playtime forever", "Median playtime two weeks",
    "Developers", "Publishers", "Categories", "Genres", "Tags",
    "Screenshots", "Movies",
]

# Colonne che ci servono davvero (evitiamo di caricare i testi lunghi)
KEEP = [
    "AppID", "Name", "Release date", "Estimated owners", "Peak CCU", "Price",
    "DLC count", "Supported languages", "Windows", "Mac", "Linux",
    "Metacritic score", "Positive", "Negative", "Achievements",
    "Median playtime forever", "Average playtime forever",
    "Developers", "Publishers", "Categories", "Genres", "Tags",
]


# ----------------------------------------------------------------------
# FUNZIONI DI SUPPORTO
# ----------------------------------------------------------------------
def load_raw(path: Path) -> pd.DataFrame:
    header = pd.read_csv(path, nrows=0).columns.tolist()
    if "DiscountDLC count" in header:
        print("Header rovinato rilevato: uso i nomi colonna espliciti.")
        df = pd.read_csv(path, header=0, names=COLS, usecols=KEEP)
    else:
        df = pd.read_csv(path, usecols=lambda c: c in KEEP)
    print(f"Righe caricate: {len(df):,}")
    return df


def to_list(x) -> list:
    """Trasforma una stringa tipo "['A', 'B']" o "A,B" in una lista Python."""
    if pd.isna(x) or str(x).strip() == "":
        return []
    x = str(x)
    if x.startswith("["):
        try:
            return [str(s).strip() for s in ast.literal_eval(x)]
        except (ValueError, SyntaxError):
            pass
    return [s.strip() for s in x.strip("[]").replace("'", "").split(",") if s.strip()]


def parse_dates(s: pd.Series) -> pd.Series:
    try:
        return pd.to_datetime(s, format="mixed", errors="coerce")
    except (TypeError, ValueError):  # pandas < 2.0
        return pd.to_datetime(s, errors="coerce")


# ----------------------------------------------------------------------
# PULIZIA
# ----------------------------------------------------------------------
def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns=lambda c: c.strip().lower().replace(" ", "_"))
    n0 = len(df)

    df = df.drop_duplicates(subset="appid")
    df = df.dropna(subset=["name"])
    df = df[df["name"].str.strip() != ""]

    # Date
    df["release_date"] = parse_dates(df["release_date"])
    df = df.dropna(subset=["release_date"])
    df["release_year"] = df["release_date"].dt.year
    df["release_month"] = df["release_date"].dt.month
    df["release_weekday"] = df["release_date"].dt.day_name()
    last_year = int(df["release_year"].max()) - 1  # l'ultimo anno e' incompleto
    df = df[df["release_year"].between(FIRST_YEAR, last_year)]
    print(f"Anni considerati: {FIRST_YEAR}-{last_year}")

    # Proprietari stimati: "100000 - 200000" -> low / high / mid
    own = (
        df["estimated_owners"].astype(str).str.replace(",", "", regex=False)
        .str.extract(r"(\d+)\s*-\s*(\d+)").astype(float)
    )
    df["owners_low"], df["owners_high"] = own[0], own[1]
    df["owners_mid"] = (df["owners_low"] + df["owners_high"]) / 2
    df = df.dropna(subset=["owners_low"])

    # Recensioni
    df["positive"] = df["positive"].fillna(0)
    df["negative"] = df["negative"].fillna(0)
    df["total_reviews"] = df["positive"] + df["negative"]
    df["positive_ratio"] = np.where(
        df["total_reviews"] > 0, df["positive"] / df["total_reviews"], np.nan
    )
    df["enough_reviews"] = df["total_reviews"] >= MIN_REVIEWS

    # Playtime in ore (nel dataset e' in minuti)
    df["median_playtime_h"] = df["median_playtime_forever"] / 60
    df["avg_playtime_h"] = df["average_playtime_forever"] / 60

    print(f"Righe dopo la pulizia: {len(df):,} (rimosse {n0 - len(df):,})")
    return df.reset_index(drop=True)


# ----------------------------------------------------------------------
# VARIABILI DERIVATE
# ----------------------------------------------------------------------
def add_features(df: pd.DataFrame) -> pd.DataFrame:
    genres = df["genres"].apply(to_list)
    cats = df["categories"].apply(to_list)
    tags = df["tags"].apply(to_list)
    langs = df["supported_languages"].apply(to_list)

    # Prezzo
    df["is_free"] = df["price"].fillna(0) == 0
    df["price_bin"] = pd.cut(
        df["price"].fillna(0),
        bins=[-0.01, 0, 5, 10, 20, 30, 60, 10_000],
        labels=["Gratis", "0-5", "5-10", "10-20", "20-30", "30-60", "60+"],
    )

    # Generi e tag
    df["n_genres"] = genres.str.len()
    df["n_tags"] = tags.str.len()
    ignore = {"Indie", "Early Access", "Free to Play", "Free To Play"}
    df["main_genre"] = genres.apply(
        lambda g: next((x for x in g if x not in ignore), "Altro")
    )
    df["is_indie"] = genres.apply(lambda g: "Indie" in g)
    df["early_access"] = genres.apply(lambda g: "Early Access" in g)

    # Modalita'
    df["singleplayer"] = cats.apply(lambda c: "Single-player" in c)
    df["multiplayer"] = cats.apply(lambda c: any("Multi-player" in x for x in c))
    df["coop"] = cats.apply(lambda c: any("Co-op" in x for x in c))

    # Lingue e piattaforme
    df["n_languages"] = langs.str.len()
    for p in ["windows", "mac", "linux"]:
        df[p] = df[p].astype(bool)
    df["n_platforms"] = df[["windows", "mac", "linux"]].sum(axis=1)

    # Sviluppatore: self-publishing come proxy di "indie" nel senso economico
    df["self_published"] = (
        df["developers"].fillna("").str.lower().str.strip()
        == df["publishers"].fillna("").str.lower().str.strip()
    )
    df["has_achievements"] = df["achievements"].fillna(0) > 0
    return df


# ----------------------------------------------------------------------
# DEFINIZIONE DI SUCCESSO
# ----------------------------------------------------------------------
def add_success(df: pd.DataFrame) -> pd.DataFrame:
    # 1) Flag binario "classico": vende E piace
    df["success_flag"] = (
        (df["owners_low"] >= SUCCESS_OWNERS)
        & df["enough_reviews"]
        & (df["positive_ratio"] >= SUCCESS_RATIO)
    ).astype(int)

    # 2) Flag per singola metrica (utili per confrontare le definizioni)
    df["hit_commercial"] = (df["owners_low"] >= SUCCESS_OWNERS).astype(int)
    df["hit_quality"] = (
        df["enough_reviews"] & (df["positive_ratio"] >= SUCCESS_RATIO)
    ).astype(int)

    # 3) Punteggio composito: media dei percentili delle 4 metriche
    m = pd.DataFrame({
        "owners": df["owners_mid"].rank(pct=True),
        "quality": df["positive_ratio"].where(df["enough_reviews"]).rank(pct=True),
        "engagement": df["median_playtime_h"].where(df["median_playtime_h"] > 0).rank(pct=True),
        "peak_ccu": df["peak_ccu"].where(df["peak_ccu"] > 0).rank(pct=True),
    })
    score = m.mean(axis=1, skipna=True)
    df["success_score"] = score.where(m.notna().sum(axis=1) >= 3)  # servono >= 3 metriche
    for c in m.columns:
        df[f"pct_{c}"] = m[c]
    return df


# ----------------------------------------------------------------------
# MAIN
# ----------------------------------------------------------------------
def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(exist_ok=True)

    df = load_raw(RAW)
    df = clean(df)
    df = add_features(df)
    df = add_success(df)
    df.to_csv(OUT, index=False)
    print(f"\nSalvato: {OUT}  ({len(df):,} giochi, {df.shape[1]} colonne)")

    # --- controlli rapidi per le slide ---
    print("\nGiochi di successo (flag):", df["success_flag"].sum(),
          f"({df['success_flag'].mean():.1%})")
    print("Giochi con >= %d recensioni: %.1f%%" % (MIN_REVIEWS, df["enough_reviews"].mean() * 100))
    print("\nValori mancanti (top 10):")
    print(df.isna().mean().sort_values(ascending=False).head(10).round(3))

    # --- primo grafico di prova: distribuzione dei proprietari (scala log) ---
    import matplotlib.pyplot as plt
    set_style()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    vc = df["owners_low"].value_counts().sort_index()
    ax.bar(range(len(vc)), vc.values, color=COLORS["main"])
    ax.set_xticks(range(len(vc)))
    ax.set_xticklabels([f"{int(x):,}" for x in vc.index], rotation=60, ha="right", fontsize=8)
    ax.set_yscale("log")
    ax.set_xlabel("Proprietari stimati (limite inferiore del bucket)")
    ax.set_ylabel("Numero di giochi (scala log)")
    ax.set_title("La grande maggioranza dei giochi su Steam vende pochissimo")
    fig.tight_layout()
    fig.savefig(FIG / "01_owners_distribution.png", dpi=200)
    print(f"Figura salvata: {FIG / '01_owners_distribution.png'}")


if __name__ == "__main__":
    main()
