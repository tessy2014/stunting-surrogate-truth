# Global surrogate explanations versus the WHO growth standard rule (v2.1)

Code for the paper **"Global Surrogate Trees Fail to Recover WHO Growth Standard Rules in Child Stunting Classification Despite High Fidelity"** (T. Badriyah, S. W. Arifhana, F. M. Humaira, R. Faradisa, A. Zakiyah), submitted to the *International Journal of Intelligent Engineering and Systems*.

The notebook checks whether global surrogates fitted to black-box classifiers (random forest, histogram gradient boosting, MLP, XGBoost) recover the WHO length/height-for-age rule that reproduces the labels of a public stunting dataset. Two surrogate families are compared: CART trees and a spline-additive logistic surrogate.

## Contents

| File | Description |
|---|---|
| `Paper6_Surrogate_Truth_Recovery.ipynb` | Full analysis, Sections 1–13. Outputs: Tables T1–T8, audit and control tables A1–A13, Figures F1–F9 |
| `Paper6_v2_1_round2_checks.ipynb` | Additional checks of revision round 2 (A14–A17); runs Sections 1–7 of the main notebook unchanged, then the new checks |
| `results_v2/` | Outputs of the run reported in the paper (v2.0 notebook) |
| `results_v2_1/` | Outputs of the round-2 checks (A14–A17) and the re-run of Sections 1–7 |
| `requirements.txt` | Python packages |

## Version history

- **v2.1** (revision round 2) adds `Paper6_v2_1_round2_checks.ipynb` and `results_v2_1/`:
  - A14: GBM and MLP early stopping with random versus grouped internal validation, and without early stopping;
  - A15, A15b: discretisation error of the WHO rule itself on 0.05, 0.1 and 0.2 cm grids, and all boundary errors against the grid-evaluated rule;
  - A16: random forests compared on the same naive test records with and without duplicate exposure, with a size-matched control;
  - A17: dataset class shares versus the probabilities used in the simulation.

  The round-2 run used scikit-learn 1.9.1. Splits, RF and MLP results are identical to v2.0; GBM and XGBoost differ slightly from the v2.0 run with scikit-learn 1.8.0 (for example, the selected XGBoost surrogate depth is 13 instead of 11). The paper reports the v2.0 results in `results_v2/`; A14 compares its variants within one run.
- **v2.0** (revision after peer review) adds the following:
  - reconciled dataset accounting (A1);
  - full disagreement and rounding audits (A2, A3);
  - rule-specification sensitivity (A4);
  - partition and fold accounting with the group assignment file (A5, A6);
  - configurations, versions and seeds (A7);
  - stratified memorisation analysis (A8);
  - extended boundary diagnostics and grid-step sensitivity (A9, A10);
  - representation controls (A11);
  - a spline-additive surrogate (A12);
  - a grouped paired bootstrap (A13);
  - ten repetitions per simulation cell.
  
  Depth selection now uses grouped cross-validation.
- **v1.0**: original submission.

## Results of the published run (`results_v2/`)

`results_v2/` holds the outputs of the run reported in the revised manuscript (Python 3.12.3, scikit-learn 1.8.0, XGBoost 3.3.0): all tables (T1–T8), audit and control tables (A1–A13), figures (F1–F9), the extracted surrogate rules, the group and fold assignment (`A6_group_assignment.csv`, grouping keys only, no labels), the boundary predictions (`A9b_boundaries_long.csv`), the simulation and bootstrap raw outputs and `summary.json`. Running the notebook writes the same files to `outputs_paper6_v2/`. The record-level file of label–rule disagreements (`A2b_disagreements_records.csv`) is not included because it contains rows of the Kaggle dataset; the notebook recreates it. `F7b_surrogate_tree_RF_top_redrawn.png` (Fig. 6 of the paper) is a redrawn version of `F7_surrogate_tree_RF_top.png` made by `F7b_redraw_tree.py`.

## 1. Install

```bash
pip install -r requirements.txt
```

Python 3.9 or newer is recommended.

## 2. Get the data (not included in this repository)

**Kaggle dataset.** Download *Stunting Toddler (Balita) Detection (121K rows)* from
https://www.kaggle.com/datasets/rendiputra/stunting-balita-detection-121k-rows
(a free Kaggle account is required), unzip it and save the CSV as:

```
data/data_balita.csv
```

**WHO growth standard tables.** The notebook downloads the four WHO length/height-for-age z-score tables automatically. If the download is blocked, get them manually from
https://www.who.int/toolkits/child-growth-standards/standards/length-height-for-age
(*Tables → z-scores*, Excel files for boys and girls, *Birth to 2 years* and *2 to 5 years*) and save them in a folder named `who/`.

Expected layout:

```
stunting-surrogate-truth/
├── Paper6_Surrogate_Truth_Recovery.ipynb
├── data/
│   └── data_balita.csv
└── who/
    ├── lhfa_boys_0-to-2-years_zscores.xlsx
    ├── lhfa_boys_2-to-5-years_zscores.xlsx
    ├── lhfa_girls_0-to-2-years_zscores.xlsx
    └── lhfa_girls_2-to-5-years_zscores.xlsx
```

## 3. Run

```bash
jupyter notebook Paper6_Surrogate_Truth_Recovery.ipynb
```

Then choose *Run All*. In the configuration cell, keep `SMOKE_TEST = False` and `QUICK = False` to reproduce the paper. The full run may take a few hours on a laptop; the simulation (Section 11) and the grouped bootstrap (Section 12) are the slowest parts.
`SMOKE_TEST = True` runs on synthetic data with approximate WHO values and is meant only for checking that the code works.

All tables, figures and machine-readable audit files are written to `outputs_paper6_v2/`. They include the group and fold assignment (`A6_group_assignment.csv`), the boundary predictions (`A9b_boundaries_long.csv`), the bootstrap outputs (`T8_bootstrap_raw.csv`) and the configurations, versions and seed schedule (`A7_configurations_versions_seeds.json`).

## Data sources and licences

- Kaggle dataset: R. Putra, *Stunting Toddler (Balita) Detection (121K rows)*, Kaggle, 2023. Please follow the licence shown on the Kaggle page.
- WHO Multicentre Growth Reference Study Group, *WHO Child Growth Standards*, World Health Organization, Geneva, 2006.
- Classification cut-offs: Regulation of the Minister of Health of the Republic of Indonesia No. 2 of 2020 on Child Anthropometric Standards.

## Citation

If you use this code, please cite the paper (citation details will be added after publication).

## Contact

Tessy Badriyah — Department of Informatics and Computer Engineering, Politeknik Elektronika Negeri Surabaya, Indonesia — tessy@pens.ac.id
