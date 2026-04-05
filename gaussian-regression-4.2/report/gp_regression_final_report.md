# Task 4.2 — Gaussian linear regression (GPML §2.1.1) on airfoil noise

**Author:**  
Cotton(Chinese name:郭登Guo Deng)  
Robin（Chinese name:张之逸 Zhang Zhiyi)  

**Student ID:**  
125260910032  
124260910075  

---

## Abstract

We apply **Bayesian linear regression with Gaussian noise** (the “standard linear model” of Rasmussen & Williams, *Gaussian Processes for Machine Learning*, **§2.1.1**) to the **UCI Airfoil Self-Noise** dataset. Inputs describe frequency, geometry, and flow conditions associated with **airfoil profiles**; the target is **scaled sound pressure level** in dB. We estimate the observation noise scale $\sigma_n$ and prior scale $\sigma_p$ by **type-II maximum likelihood** (marginal likelihood), compute the Gaussian posterior over weights, and report **train/test RMSE**, **posterior mean coefficients**, and **predictive uncertainty** on the test set. Two figures summarize calibration: observed versus posterior mean on test points, and standardized residual histograms. The linear model is interpretable but only partially captures the nonlinear structure of the data ($R^2 \approx 0.43$ on the held-out split reported below).

---

## 1. Introduction and assignment mapping

The portfolio asks for **Gaussian regression** on a dataset of **noise from different wing (airfoil) profiles**. We use the public **Airfoil Self-Noise** benchmark, which records **aeroacoustic response** (dB) under varying **NACA-type** configurations and flow parameters — a standard surrogate when a course-specific CSV is not provided.

The theoretical reference is **§2.1.1** only: a **linear** function $f(x)=x^\top w$ with **Gaussian likelihood** and **Gaussian prior** on $w$. This is **weight-space** inference, **not** the kernel / function-space Gaussian process of later sections.

---

## 2. Dataset

**Source:** UCI Machine Learning Repository — [Airfoil Self-Noise](https://archive.ics.uci.edu/ml/datasets/Airfoil+Self-Noise) (Brooks et al.; NASA wind-tunnel style experiments). **Local file:** `data/airfoil_self_noise.dat` ($n=1503$ rows).

**Variables:**

| Index | Feature | Description |
|------:|---------|-------------|
| 1 | `frequency_Hz` | Frequency (Hz) |
| 2 | `angle_deg` | Angle of attack (degrees) |
| 3 | `chord_m` | Chord length (m) |
| 4 | `velocity_ms` | Free-stream velocity (m/s) |
| 5 | `displacement_m` | Suction-side displacement thickness (m) |
| **target** | **sound pressure (dB)** | Scaled sound pressure level |

**Preprocessing:** 80% / 20% **random** train / test split with fixed RNG seed (`20260405` in `blm_section211_airfoil.py`). All five inputs are **standardized** using **train** mean and standard deviation; a **bias column** (constant 1) is appended, so the design matrix has $d=6$ columns.

---

## 3. Model (GPML §2.1.1, compact)

**Likelihood** (i.i.d. Gaussian noise):

$$
y = x^\top w + \varepsilon,\qquad \varepsilon \sim \mathcal N(0,\sigma_n^2).
$$

**Prior** on weights (isotropic):

$$
w \sim \mathcal N(0,\sigma_p^2 I).
$$

Stacking inputs as columns of $X\in\mathbb R^{d\times n}$ (GPML convention), the **posterior** is Gaussian:

$$
A = \sigma_n^{-2} X X^\top + \sigma_p^{-2} I,\qquad
\bar w = \sigma_n^{-2} A^{-1} X y,\qquad
p(w\mid X,y)=\mathcal N(\bar w, A^{-1})
$$

(equations (2.7)–(2.8)). The **predictive mean** for $f_\ast = x_\ast^\top w$ is $x_\ast^\top \bar w$; the **predictive variance** for $f_\ast$ is $x_\ast^\top A^{-1} x_\ast$ (equation (2.9)). For a **new noisy observation** $y_\ast$, we add $\sigma_n^2$ to that variance.

**Hyperparameters:** we maximize $\log p(y\mid X)$ under

$$
y \mid X \sim \mathcal N\bigl(0,\ \sigma_p^2 X^\top X + \sigma_n^2 I_n\bigr)
$$

using **L-BFGS-B** on $(\log\sigma_n,\log\sigma_p)$.

---

## 4. Implementation summary

- **Language:** Python 3; **numerics:** Cholesky factorization (`scipy.linalg.cho_factor` / `cho_solve`) for stability.  
- **Training:** $n_{\mathrm{train}}=1202$, **test:** $n_{\mathrm{test}}=301$.  
- **Figures:** `blm_section211_make_figures.py` (matplotlib, non-interactive backend).

---

## 5. Numerical results

### 5.1 Fitted hyperparameters and marginal likelihood

Values below are taken from `data/blm_airfoil_metrics.csv` after a full pipeline run.

| Quantity | Value |
|----------|------:|
| $\sigma_n$ (noise s.d., ML-II) | **4.806** |
| $\sigma_p$ (prior s.d. on each weight) | **50.949** |
| $\log p(y\mid X)$ on training set | **−3627.19** |
| Optimizer converged | **True** |

The large $\sigma_p$ indicates a **relatively weak** prior on $w$, so the fit is driven mainly by the likelihood.

### 5.2 Posterior mean $\bar w$ (interpretation)

Coefficients refer to **standardized** inputs plus bias (intercept in dB scale).

| Name | Posterior mean $\bar w$ |
|------|------------------------:|
| bias | **124.64** |
| frequency_Hz | **−4.06** |
| angle_deg | **−2.50** |
| chord_m | **−3.38** |
| velocity_ms | **+1.55** |
| displacement_m | **−2.09** |

**Reading:** higher frequency and larger chord (in standardized units) are associated with **lower** predicted noise in this linear fit; higher velocity with **higher** predicted noise. These signs should be read as **associations under a misspecified linear model**, not causal effects.

### 5.3 Predictive accuracy (test split)

| Metric | Train | Test |
|--------|------:|-----:|
| RMSE (dB) | **4.794** | **4.842** |

Additional diagnostics on the **test** set (computed from `blm_airfoil_test_predictions.csv`):

| Diagnostic | Value |
|------------|------:|
| Mean absolute error (MAE), dB | **3.78** |
| Coefficient of determination $R^2$ vs. predicting $\bar y$ | **0.43** |
| Range of observed $y$ on test (dB) | **104.13 – 139.44** |

Train and test RMSE are close, so there is **no strong sign of overfitting** on this split; the gap between RMSE $\approx 4.8$ dB and the inherent nonlinearity of the problem suggests a **linear model limitation**, not a tuning artifact.

### 5.4 Figures

**Figure 1 — Test set: observed $y$ vs. posterior predictive mean** (error bars $\pm 1.96\,\sqrt{\mathrm{Var}(f_\ast)+\sigma_n^2}$). Points should scatter around the diagonal if the model is well calibrated on average; vertical spread reflects epistemic plus aleatory uncertainty.

![Figure 1: Test observations versus posterior mean of $f$ with approximate 95% predictive intervals.](../figures/blm_airfoil_y_vs_fhat.png)

**Figure 2 — Standardized residuals on the test set.** Histogram of $(y - \hat f)/\sqrt{\mathrm{Var}(f_\ast)+\sigma_n^2}$ compared to $\mathcal N(0,1)$. This is a **rough** check: the generative process is not exactly our linear-Gaussian model, so perfect normality is not expected.

![Figure 2: Histogram of standardized test residuals vs. standard normal density.](../figures/blm_airfoil_residuals.png)

---

## 6. Discussion

The assignment restricts us to **§2.1.1** (linear Gaussian regression). The Airfoil dataset is known to be **moderately nonlinear**; a strict linear map achieves **useful but limited** accuracy (test RMSE $\approx 4.8$ dB, $R^2 \approx 0.43$). Natural extensions **outside** the strict §2.1.1 scope would be **basis expansions**, **splines**, or a **Gaussian process** on functions (GPML Ch. 2.2+).

---

## 7. Reproducibility

```bash
cd gaussian-regression-4.2/code
python3 blm_section211_airfoil.py
python3 blm_section211_make_figures.py
```

Repository layout for this part follows the same pattern as [poisson-gaussian-wasserstein](https://github.com/gordoncottonguo-jpg/poisson-gaussian-wasserstein) (`code/`, `data/`, `figures/`, `report/`).

---

## 8. Reference

C. E. Rasmussen & C. K. I. Williams, *Gaussian Processes for Machine Learning*, MIT Press, 2006 — **§2.1.1 The Standard Linear Model**.
