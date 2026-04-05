# Part 3 — Gaussian linear regression (Task 4.2)

Bayesian **linear** regression with Gaussian noise and a Gaussian prior on weights, as in Rasmussen & Williams, *Gaussian Processes for Machine Learning*, **§2.1.1**. This is **not** kernel GP regression (Chapter 2.2+); the assignment explicitly refers to §2.1.1.

## Dataset

[UCI Airfoil Self-Noise](https://archive.ics.uci.edu/ml/datasets/Airfoil+Self-Noise): scaled sound pressure level (dB) vs frequency, angle of attack, chord length, velocity, and suction-side displacement thickness — aligned with the portfolio theme “noise from different wing profiles.”

Local file: `data/airfoil_self_noise.dat`.

## Reproduction

```bash
cd gaussian-regression-4.2/code
python3 blm_section211_airfoil.py
python3 blm_section211_make_figures.py
```

Random seed and train/test split are fixed in `blm_section211_airfoil.py` for reproducibility.

## Outputs

- **Metrics:** `data/blm_airfoil_metrics.csv` (noise scale $\sigma_n$, prior scale $\sigma_p$, log marginal likelihood, RMSE).  
- **Posterior mean weights:** `data/blm_airfoil_posterior_weights.csv`.  
- **Test predictions:** `data/blm_airfoil_test_predictions.csv`.  
- **Figures:** `figures/blm_airfoil_y_vs_fhat.png`, `figures/blm_airfoil_residuals.png`.

## Report

`report/gp_regression_final_report.md` (source) and `report/gp_regression_final_report.pdf` (submission).

## Reference

C. E. Rasmussen & C. K. I. Williams, *Gaussian Processes for Machine Learning*, MIT Press, 2006, §2.1.1.
