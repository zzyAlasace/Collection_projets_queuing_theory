# Tâche 4.2 — Régression gaussienne (modèle linéaire, GPML §2.1.1)

**Author:**  
Cotton(Chinese name:郭登Guo Deng)  
Robin（Chinese name:张之逸 Zhang Zhiyi)  

**Student ID:**  
125260910032  
124260910075  

---

## 1. Énoncé (portfolio)

On applique une **régression gaussienne** au jeu de données sur le **bruit** associé à différents **profils d’aile** (configuration aérodynamique / géométrie d’extrados). Le modèle théorique suit la **section 2.1.1** de Rasmussen & Williams, *Gaussian Processes for Machine Learning* : le **modèle linéaire standard** avec **bruit gaussien i.i.d.** et **prior gaussien** sur les poids.

## 2. Données

Nous utilisons le jeu **Airfoil Self-Noise** (UCI), couramment cité pour l’aéroacoustique de profils NACA : variables d’entrée (fréquence, incidence, corde, vitesse, épaisseur de déplacement côté succion) et cible = **niveau de pression acoustique** (dB). Fichier : `data/airfoil_self_noise.dat` (téléchargé depuis l’[archive UCI](https://archive.ics.uci.edu/ml/datasets/Airfoil+Self-Noise)).

Découpage **80 % / 20 %** train / test, graine fixée. Les entrées sont **centrées et réduites** sur le train (le biais reste dans la matrice de design).

## 3. Théorie — §2.1.1 (rappel fidèle au livre)

Modèle linéaire avec bruit gaussien :


$$
f(x)=x^\top w,\qquad y=f(x)+\varepsilon,\qquad \varepsilon\sim\mathcal N(0,\sigma_n^2).
$$


Prior sur les poids :


$$
w\sim\mathcal N(0,\Sigma_p),\qquad \Sigma_p=\sigma_p^2 I
$$


(isotrope, hyperparamètre $\sigma_p$ estimé par vraisemblance marginale, voir ci‑dessous).

Avec la convention du livre où **$X\in\mathbb R^{d\times n}$** a pour colonnes les entrées $x_i$ (ici $x_i$ inclut le terme constant 1), la **postérieure** sur $w$ est gaussienne :


$$
A=\sigma_n^{-2}XX^\top+\Sigma_p^{-1},\qquad
\bar w=\sigma_n^{-2}A^{-1}Xy,
\qquad
p(w\mid X,y)=\mathcal N(\bar w,A^{-1})
$$


(équations (2.7)–(2.8)).

La **distribution prédictive** pour la fonction latente $f_\ast=f(x_\ast)$ est


$$
p(f_\ast\mid x_\ast,X,y)=\mathcal N\!\left(\frac{1}{\sigma_n^2}x_\ast^\top A^{-1}Xy,\;x_\ast^\top A^{-1}x_\ast\right),
$$


(équation (2.9)) — ce qui coïncide avec $x_\ast^\top\bar w$ pour la moyenne. Pour une **nouvelle observation** $y_\ast$, on ajoute $\sigma_n^2$ à la variance prédictive de $f_\ast$.

## 4. Inférence des hyperparamètres $(\sigma_n,\sigma_p)$

Nous maximisons la **log‑vraisemblance marginale** $\log p(y\mid X)$ sous le modèle marginal


$$
y\mid X \sim \mathcal N\bigl(0,\;\sigma_p^2 X^\top X+\sigma_n^2 I_n\bigr),
$$


équivalente à la marginalisation de $w$ (voir eq. (2.6) du livre). L’optimisation est faite par **L‑BFGS‑B** sur $(\log\sigma_n,\log\sigma_p)$.

## 5. Résultats numériques

Les valeurs à jour figurent dans `data/blm_airfoil_metrics.csv` après exécution des scripts. Les **coefficients moyens a posteriori** $\bar w$ sont dans `data/blm_airfoil_posterior_weights.csv`.

**Remarque** : la relation bruit ↔ descripteurs dans ce jeu est **non linéaire** ; un modèle **strictement linéaire** (§2.1.1) donne des prédictions utiles mais limitées (RMSE de l’ordre de quelques dB). Une extension naturelle (hors strict §2.1.1) serait d’enrichir $x$ (bases polynomiales, splines) ou de passer au **GP** du chapitre 2 suivant.

## 6. Figures

- `figures/blm_airfoil_y_vs_fhat.png` : nuage test **observé vs moyenne prédictive** de $f$, avec barres d’erreur basées sur $\sqrt{\mathrm{Var}(f_\ast)+\sigma_n^2}$.
- `figures/blm_airfoil_residuals.png` : histogramme des résidus standardisés sur le test, comparé à $\mathcal N(0,1)$ (contrôle grossier du calibrage).

## 7. Reproductibilité

```bash
cd code
python3 blm_section211_airfoil.py
python3 blm_section211_make_figures.py
```

Structure du dépôt alignée sur [poisson-gaussian-wasserstein](https://github.com/gordoncottonguo-jpg/poisson-gaussian-wasserstein).

## 8. Référence

C. E. Rasmussen & C. K. I. Williams, *Gaussian Processes for Machine Learning*, MIT Press, 2006 — **§2.1.1 The Standard Linear Model**.
