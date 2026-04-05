"""
Tâche 4.2 — Régression gaussienne (modèle linéaire bayésien, GPML §2.1.1).
Jeu de données : UCI Airfoil Self-Noise (bruit aéroacoustique / profils d’aile).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

RNG = np.random.default_rng(20260405)


def load_airfoil(path: Path) -> tuple[np.ndarray, np.ndarray, list[str]]:
    """Colonnes UCI : 5 entrées + niveau de pression (dB)."""
    raw = pd.read_csv(path, sep=r"\s+", header=None, engine="python")
    feature_names = [
        "frequency_Hz",
        "angle_deg",
        "chord_m",
        "velocity_ms",
        "displacement_m",
    ]
    y = raw.iloc[:, 5].to_numpy(dtype=np.float64)
    X = raw.iloc[:, :5].to_numpy(dtype=np.float64)
    return X, y, feature_names


def standardize(
    X_train: np.ndarray, X_other: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    mu = X_train.mean(axis=0)
    s = X_train.std(axis=0)
    s = np.where(s < 1e-12, 1.0, s)
    return (X_train - mu) / s, (X_other - mu) / s, mu, s


def design_matrix(X_std: np.ndarray) -> np.ndarray:
    """Matrice de design Φ (n × d) : biais + caractéristiques."""
    n = X_std.shape[0]
    return np.column_stack([np.ones(n, dtype=np.float64), X_std])


def log_marginal_likelihood(
    log_sn: float, log_sp: float, X_dn: np.ndarray, y: np.ndarray
) -> float:
    """
    log p(y | X) pour y ~ N(0, X^T Σ_p X + σ_n^2 I) avec Σ_p = σ_p^2 I, X est (d×n).
    """
    sigma_n = np.exp(log_sn)
    sigma_p = np.exp(log_sp)
    n = y.shape[0]
    d = X_dn.shape[0]
    sigma_p = float(sigma_p)
    sigma_n = float(sigma_n)
    sigma_p2 = sigma_p**2
    sigma_n2 = sigma_n**2

    k_y = sigma_p2 * (X_dn.T @ X_dn) + sigma_n2 * np.eye(n)
    try:
        c, low = cho_factor(k_y, lower=True, check_finite=False)
    except np.linalg.LinAlgError:
        return -np.inf

    alpha = cho_solve((c, low), y, check_finite=False)
    log_det = 2.0 * np.sum(np.log(np.diag(c)))
    return float(-0.5 * y @ alpha - 0.5 * log_det - 0.5 * n * np.log(2 * np.pi))


def neg_log_marginal(theta: np.ndarray, X_dn: np.ndarray, y: np.ndarray) -> float:
    ll = log_marginal_likelihood(theta[0], theta[1], X_dn, y)
    return -ll if np.isfinite(ll) else 1e12


def posterior_weights(
    X_dn: np.ndarray, y: np.ndarray, sigma_n: float, sigma_p: float
) -> tuple[np.ndarray, np.ndarray]:
    """Éq. (2.8) GPML : A = σ_n^{-2} X X^T + Σ_p^{-1},  w̄ = σ_n^{-2} A^{-1} X y."""
    sigma_n2 = sigma_n**2
    sigma_p2 = sigma_p**2
    sn_inv_xx = (1.0 / sigma_n2) * (X_dn @ X_dn.T)
    a_mat = sn_inv_xx + (1.0 / sigma_p2) * np.eye(X_dn.shape[0])
    c, low = cho_factor(a_mat, lower=True, check_finite=False)
    xy = X_dn @ y
    w_mean = (1.0 / sigma_n2) * cho_solve((c, low), xy, check_finite=False)
    a_inv = cho_solve((c, low), np.eye(X_dn.shape[0]), check_finite=False)
    return w_mean.reshape(-1), a_inv


def predict_latent(
    phi_star: np.ndarray, w_mean: np.ndarray, a_inv: np.ndarray
) -> tuple[float, float]:
    """Éq. (2.9) : moyenne et variance de f_* (sans bruit d’observation)."""
    m = float(phi_star @ w_mean)
    v = float(phi_star @ a_inv @ phi_star)
    return m, max(v, 1e-18)


def main() -> None:
    dat_path = DATA / "airfoil_self_noise.dat"
    if not dat_path.exists():
        raise FileNotFoundError(
            f"Fichier manquant : {dat_path}. Télécharger depuis UCI Airfoil Self-Noise."
        )

    X, y, feat_names = load_airfoil(dat_path)
    idx = np.arange(len(y))
    RNG.shuffle(idx)
    n_train = int(0.8 * len(y))
    tr, te = idx[:n_train], idx[n_train:]
    X_tr, y_tr = X[tr], y[tr]
    X_te, y_te = X[te], y[te]

    X_tr_s, X_te_s, mu, s = standardize(X_tr, X_te)
    phi_tr = design_matrix(X_tr_s)
    phi_te = design_matrix(X_te_s)
    X_dn = phi_tr.T

    res = minimize(
        neg_log_marginal,
        x0=np.array([np.log(0.5), np.log(1.0)]),
        args=(X_dn, y_tr),
        method="L-BFGS-B",
        bounds=[(-4.0, 4.0), (-4.0, 6.0)],
        options={"maxiter": 300},
    )
    sigma_n = float(np.exp(res.x[0]))
    sigma_p = float(np.exp(res.x[1]))

    w_mean, a_inv = posterior_weights(X_dn, y_tr, sigma_n, sigma_p)

    def batch_predict(phi: np.ndarray):
        m = phi @ w_mean
        v = np.einsum("ij,jk,ik->i", phi, a_inv, phi)
        v = np.maximum(v, 1e-18)
        return m, np.sqrt(v)

    m_tr, std_f_tr = batch_predict(phi_tr)
    m_te, std_f_te = batch_predict(phi_te)

    rmse_tr = float(np.sqrt(np.mean((y_tr - m_tr) ** 2)))
    rmse_te = float(np.sqrt(np.mean((y_te - m_te) ** 2)))

    ll_opt = log_marginal_likelihood(np.log(sigma_n), np.log(sigma_p), X_dn, y_tr)

    metrics = pd.DataFrame(
        [
            {
                "sigma_n": sigma_n,
                "sigma_p_prior_weights": sigma_p,
                "log_marginal_likelihood_train": ll_opt,
                "optimizer_success": bool(res.success),
                "rmse_train": rmse_tr,
                "rmse_test": rmse_te,
                "n_train": len(y_tr),
                "n_test": len(y_te),
            }
        ]
    )
    metrics.to_csv(DATA / "blm_airfoil_metrics.csv", index=False)

    pred_te = pd.DataFrame(
        {
            "y_true": y_te,
            "f_mean": m_te,
            "f_std": std_f_te,
            "y_std_total": np.sqrt(std_f_te**2 + sigma_n**2),
        }
    )
    pred_te.to_csv(DATA / "blm_airfoil_test_predictions.csv", index=False)

    coef = pd.DataFrame(
        {"name": ["bias"] + feat_names, "w_mean": w_mean}
    )
    coef.to_csv(DATA / "blm_airfoil_posterior_weights.csv", index=False)

    np.savez(
        DATA / "blm_airfoil_standardize.npz",
        mu=mu,
        s=s,
        sigma_n=sigma_n,
        sigma_p=sigma_p,
        w_mean=w_mean,
    )

    print("Wrote:", DATA / "blm_airfoil_metrics.csv")
    print(metrics.to_string(index=False))


if __name__ == "__main__":
    main()
