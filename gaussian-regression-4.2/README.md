# gaussian-regression-4.2

**Portfolio — tâche 4.2 « Régression gaussienne »** (GPML **§2.1.1**, modèle linéaire bayésien + bruit gaussien).

## Données

Jeu **[Airfoil Self-Noise](https://archive.ics.uci.edu/ml/datasets/Airfoil+Self-Noise)** (UCI) : bruit aéroacoustique en fonction de paramètres de profil / écoulement — correspond au thème « bruit produit par différents profils d’ailes d’avion » du sujet.

Fichier local : `data/airfoil_self_noise.dat` (téléchargement automatique possible via l’URL UCI indiquée dans le rapport).

## Méthode (résumé)

- Modèle \(y = x^\top w + \varepsilon\), \(\varepsilon\sim\mathcal N(0,\sigma_n^2)\), prior \(w\sim\mathcal N(0,\sigma_p^2 I)\).
- Postérieur et prédiction : équations **(2.8)–(2.9)** du livre.
- Hyperparamètres \((\sigma_n,\sigma_p)\) par **maximisation de** \(\log p(y\mid X)\) (vraisemblance marginale).

> Ce n’est **pas** la régression par processus gaussien à noyau (ch. 2.2+) : le sujet renvoie explicitement à **§2.1.1**.

## Structure

```text
gaussian-regression-4.2/
├── README.md
├── report/
│   └── gp_regression_final_report.md
├── code/
│   ├── blm_section211_airfoil.py
│   └── blm_section211_make_figures.py
├── data/
│   ├── airfoil_self_noise.dat
│   ├── blm_airfoil_metrics.csv
│   ├── blm_airfoil_test_predictions.csv
│   ├── blm_airfoil_posterior_weights.csv
│   └── blm_airfoil_standardize.npz
└── figures/
    ├── blm_airfoil_y_vs_fhat.png
    └── blm_airfoil_residuals.png
```

## Reproduction

```bash
cd gaussian-regression-4.2/code
python3 blm_section211_airfoil.py
python3 blm_section211_make_figures.py
```

Alignement de la forme du rendu sur [poisson-gaussian-wasserstein](https://github.com/gordoncottonguo-jpg/poisson-gaussian-wasserstein).

## Référence

Rasmussen & Williams, *Gaussian Processes for Machine Learning*, MIT Press, 2006 — **§2.1.1**.
