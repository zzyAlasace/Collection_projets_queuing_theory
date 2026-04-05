# Collection_projets_queuing_theory

Dépôt unique pour le portfolio : **trois parties** regroupées afin de fournir un seul lien au correcteur.

**URL GitHub attendue :** [https://github.com/zzyAlasace/Collection_projets_queuing_theory](https://github.com/zzyAlasace/Collection_projets_queuing_theory)

## Contenu

| Partie | Dossier | Rapport (Markdown + **PDF obligatoire**) |
|--------|---------|------------------------------------------|
| 1 | [`poisson-gaussian-wasserstein/`](poisson-gaussian-wasserstein/) | `report/poisson_w1_final_report.md` + `poisson_w1_final_report.pdf` |
| 2 | [`Pagerank-hw/`](Pagerank-hw/) | `report/pagerank_report.markdown` + `report/pagerank_report.pdf` |
| 3 | [`gaussian-regression-4.2/`](gaussian-regression-4.2/) | `report/gp_regression_final_report.md` + `gp_regression_final_report.pdf` |

Les rapports incluent en tête le bloc **Author / Student ID** (même forme que le rapport PageRank).

## Générer les PDF (requis après modification du `.md`)

Prérequis : `pandoc`, `xelatex`, police **Noto Serif CJK** (pour les noms en chinois).

```bash
cd Collection_projets_queuing_theory
chmod +x scripts/build_pdfs.sh
./scripts/build_pdfs.sh
```

## Reproductibilité rapide

**Poisson / Wasserstein** — `poisson-gaussian-wasserstein/code/`  
**PageRank** — `Pagerank-hw/pagerank.py` et dossier `results/`  
**Régression gaussienne (4.2)** — `gaussian-regression-4.2/code/`

Détails dans le `README.md` de chaque sous-dossier.

## Pousser vers GitHub

Créer le dépôt vide `Collection_projets_queuing_theory` sous le compte **zzyAlasace**, puis :

```bash
cd Collection_projets_queuing_theory
git init
git branch -M main
git add -A
git commit -m "Collection: Poisson-Wasserstein, PageRank, régression gaussienne (4.2)"
git remote add origin https://github.com/zzyAlasace/Collection_projets_queuing_theory.git
git push -u origin main
```

(Utiliser un **Personal Access Token** ou **SSH**, pas le mot de passe du compte.)

Voir aussi [`ATTRIBUTION.md`](ATTRIBUTION.md).
