# Course portfolio — queueing theory & related models

This repository bundles **three assignments** into one submission. Each part has its own folder, code, data, figures, and a written report (**Markdown + PDF**).

| Part | Folder | Report (read the PDF for grading) |
|------|--------|-------------------------------------|
| 1 | [`poisson-gaussian-wasserstein/`](poisson-gaussian-wasserstein/) | `report/poisson_w1_final_report.pdf` |
| 2 | [`Pagerank-hw/`](Pagerank-hw/) | `report/pagerank_report.pdf` |
| 3 | [`gaussian-regression-4.2/`](gaussian-regression-4.2/) | `report/gp_regression_final_report.pdf` |

All reports begin with the same **Author** and **Student ID** block. Third-party sources are credited in [`ATTRIBUTION.md`](ATTRIBUTION.md).

---

## Prerequisites

- **Python 3.10+** with `numpy`, `pandas`, `scipy`, `matplotlib`.  
- **Part 1 (figures script only):** `plotly` and `kaleido` if you want to regenerate PNGs from `poisson_w1_make_figures.py` (pre-built figures are already in `figures/`).  
- **Part 2:** only standard scientific stack; `pagerank.py` writes CSV/PNG under `results/`.  
- **Part 3:** same stack as Part 2.

Install example:

```bash
pip install numpy pandas scipy matplotlib
# optional, for Poisson figure regeneration:
pip install plotly kaleido
```

---

## Part 1 — Poisson vs Gaussian (1-Wasserstein)

**Question:** When is $\mathcal N(\lambda,\lambda)$ a good approximation to $\mathrm{Poisson}(\lambda)$?

```bash
cd poisson-gaussian-wasserstein/code
python3 poisson_w1_final.py
```

**Outputs:** the script writes CSV files into the **current working directory** (`code/`): `poisson_w1_metrics.csv`, `poisson_w1_thresholds.csv`, `poisson_w1_selected.csv`, plus optional `lln_path.csv` / `clt_zscores.csv`. The repository already includes copies under `data/` matching the last committed run.

Optional figures (requires Plotly):

```bash
python3 poisson_w1_make_figures.py
```

**Included artifacts:** metrics CSVs, PNGs under `figures/`, report under `report/`.

---

## Part 2 — PageRank (Markov chain)

**Question:** Compare power iteration vs random-walk simulation for PageRank on a random graph.

```bash
cd Pagerank-hw
python3 pagerank.py
```

**Outputs:** CSV and PNG files under `results/` (convergence, distances, top nodes). The committed `results/` already match a full run; re-running overwrites them with a new random graph unless you fix the random seed in code.

**Report:** `report/pagerank_report.markdown` (source) and `report/pagerank_report.pdf` (submission).

---

## Part 3 — Task 4.2: Bayesian linear regression (GPML §2.1.1)

**Goal:** Gaussian linear model on the **Airfoil Self-Noise** dataset (noise level vs wing / flow descriptors), following Rasmussen & Williams, *Gaussian Processes for Machine Learning*, **§2.1.1**.

```bash
cd gaussian-regression-4.2/code
python3 blm_section211_airfoil.py
python3 blm_section211_make_figures.py
```

**Outputs:**  
- `../data/blm_airfoil_metrics.csv`, `blm_airfoil_posterior_weights.csv`, `blm_airfoil_test_predictions.csv`, `blm_airfoil_standardize.npz`  
- `../figures/blm_airfoil_y_vs_fhat.png`, `blm_airfoil_residuals.png`

**Data file:** `gaussian-regression-4.2/data/airfoil_self_noise.dat` (UCI [Airfoil Self-Noise](https://archive.ics.uci.edu/ml/datasets/Airfoil+Self-Noise)).

---

## Regenerating PDF reports (optional)

If you edit a `.md` report and need new PDFs (requires **pandoc**, **XeLaTeX**, and a CJK font such as **Noto Serif CJK**):

```bash
# Ubuntu/Debian example
sudo apt-get install -y pandoc texlive-xetex texlive-lang-chinese fonts-noto-cjk

cd Collection_projets_queuing_theory   # repository root
./scripts/build_pdfs.sh
```

---

## Maintainer note: updating GitHub

See [`docs/maintainer_git.md`](docs/maintainer_git.md) for `git commit` / `git push` (not needed for reading or reproducing the science).
