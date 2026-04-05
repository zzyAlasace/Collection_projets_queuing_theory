"""
Figures pour la régression linéaire bayésienne (§2.1.1) sur Airfoil Self-Noise.
"""
from __future__ import annotations

import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIG = ROOT / "figures"
FIG.mkdir(parents=True, exist_ok=True)


def main() -> None:
    p_te = DATA / "blm_airfoil_test_predictions.csv"
    p_m = DATA / "blm_airfoil_metrics.csv"
    if not p_te.exists() or not p_m.exists():
        raise FileNotFoundError("Exécuter d’abord blm_section211_airfoil.py.")

    te = pd.read_csv(p_te)
    met = pd.read_csv(p_m)
    sigma_n = float(met["sigma_n"].iloc[0])
    z = 1.96

    y = te["y_true"].to_numpy()
    m = te["f_mean"].to_numpy()
    sy = te["y_std_total"].to_numpy()

    plt.rcParams.update(
        {
            "figure.figsize": (8, 6),
            "font.size": 11,
            "axes.grid": True,
            "grid.alpha": 0.25,
        }
    )

    fig, ax = plt.subplots()
    lo = min(y.min(), m.min()) - 2
    hi = max(y.max(), m.max()) + 2
    ax.plot([lo, hi], [lo, hi], color="gray", ls="--", lw=1.5, label="y = f (identité)")
    ax.errorbar(
        y,
        m,
        yerr=z * sy,
        fmt="o",
        ms=3,
        alpha=0.35,
        elinewidth=0.6,
        capsize=0,
        color="tab:blue",
        label="Test : f moyen ± 1,96 σ_y",
    )
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("Niveau observé y (dB)")
    ax.set_ylabel("Prédiction f (moyenne postérieure)")
    ax.set_title("Airfoil Self-Noise — régression gaussienne (modèle linéaire §2.1.1)")
    ax.legend(loc="upper left")
    fig.tight_layout()
    out1 = FIG / "blm_airfoil_y_vs_fhat.png"
    fig.savefig(out1, dpi=160)
    plt.close(fig)

    resid = (y - m) / sy
    fig2, ax2 = plt.subplots()
    ax2.hist(resid, bins=35, density=True, color="tab:green", alpha=0.55, edgecolor="white")
    xs = np.linspace(-4, 4, 200)
    ax2.plot(xs, (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * xs**2), color="black", lw=2, label="N(0,1)")
    ax2.set_xlabel("(y − f̄) / √(Var(f)+σ_n²)")
    ax2.set_ylabel("densité")
    ax2.set_title("Résidus standardisés (test) — vérification grossière")
    ax2.legend()
    fig2.tight_layout()
    out2 = FIG / "blm_airfoil_residuals.png"
    fig2.savefig(out2, dpi=160)
    plt.close(fig2)

    print("Wrote:", out1)
    print("Wrote:", out2)
    print(f"(σ_n ML-II ≈ {sigma_n:.4f})")


if __name__ == "__main__":
    main()
