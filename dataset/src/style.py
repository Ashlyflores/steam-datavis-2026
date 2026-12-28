"""
style.py
Palette e stile comuni: importatelo in OGNI notebook/script con
    from style import COLORS, PALETTE, set_style
    set_style()
Palette basata su Okabe-Ito (leggibile anche da chi e' daltonico).
"""
import matplotlib.pyplot as plt
import seaborn as sns

COLORS = {
    "main": "#0072B2",       # blu: colore base
    "highlight": "#D55E00",  # arancio: per evidenziare il messaggio
    "positive": "#009E73",   # verde
    "neutral": "#999999",    # grigio: elementi di contesto
    "accent": "#E69F00",     # giallo-arancio
    "light": "#56B4E9",      # azzurro
    "purple": "#CC79A7",
}

PALETTE = ["#0072B2", "#D55E00", "#009E73", "#E69F00", "#56B4E9", "#CC79A7", "#999999"]


def set_style():
    sns.set_theme(style="whitegrid", palette=PALETTE)
    plt.rcParams.update({
        "figure.dpi": 100,
        "savefig.dpi": 200,
        "font.size": 12,
        "axes.titlesize": 15,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",   # titolo allineato a sinistra
        "axes.labelsize": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "grid.alpha": 0.3,
        "legend.frameon": False,
    })
