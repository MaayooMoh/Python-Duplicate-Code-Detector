# Python Duplicate Code Detector

Machine Learning project for detecting duplicate and similar Python code using code similarity, feature engineering, and classification models.

**University project — AIS301 | Milestone 1: data and EDA verified. Milestone 2: planned.**

## Problem and objectives

The proposed detector accepts two Python programs and predicts whether they solve the same programming problem or a different one. The objectives are to inspect an authentic dataset, extract understandable lexical and structural features, measure their relationship to the target, and establish a reproducible baseline for later model comparison. The current label is a documented semantic similarity proxy, not a proof of equivalence or a four-class clone taxonomy.

## Dataset

The IBM Research [Project CodeNet Python800](docs/DATASET_SOURCE.md) benchmark contains human competition submissions from AIZU Online Judge and AtCoder, originally collected for CodeNet (2021). It was not collected from Kaggle or GitHub. The original raw source contains 240,000 Python programs across 800 problems. We preserve the selected 10,000 programs and their original 20,000 frozen pairs.

| Quantity | Count |
|---|---:|
| Raw programs | 240,000 |
| Eligible after cleaning | 235,593 |
| Frozen source programs | 10,000 |
| Frozen code pairs | 20,000 |
| Training / validation / test pairs | 14,000 / 3,000 / 3,000 |
| Label 1 / label 0 | 10,000 / 10,000 |
| Numeric features | 8 (7 in linear baseline) |

Label 1 means same problem; label 0 means different problems. These are derived from documented problem relationships, not manual clone labels. The split separates problems, submissions and exact/format-normalized hashes across partitions. Original source and licensing: [Data card](docs/DATA_CARD.md), [source](docs/DATASET_SOURCE.md), [data layout](data/README.md).

## Cleaning and feature engineering

- Audited missing values, source validity, labels, exact/reversed/self pairs, and leakage.
- Excluded 4,379 AST-incompatible submissions and 28 cross-problem identical-code records. There were no missing values.
- Retained genuine outliers and distinct valid positive pairs. No artificial data or new labels were generated.
- Used character, line and token counts, symmetric pair-length features, token Jaccard and AST-node Jaccard.
- Fit VIF analysis, TF-IDF and baseline scaling on training data only.

## Exploratory analysis and baseline

The 19 actual EDA figures cover distributions, class balance, correlations, PCA/t-SNE, lexical analyses, embedding visualization, validation confusion matrix and learning curve. All results are stored with the notebook.

| Model | Validation accuracy | Macro F1 | Average precision |
|---|---:|---:|---:|
| Dummy | 0.500 | 0.3333 | 0.5000 |
| Logistic Regression | 0.789 | 0.7889 | 0.8822 |

Token and AST similarities have higher medians for positive pairs. The learning curve levels off around 0.79 macro F1. These are validation results only; no held-out test performance is reported.

![Training class distribution](results/milestone_1/figures/03_class_distribution.png)
![Feature correlations](results/milestone_1/figures/08_correlation_heatmap.png)
![Baseline learning curve](results/milestone_1/figures/19_learning_curve.png)

[All 19 plots](results/milestone_1/figures/) · [Numeric results](results/milestone_1/tables/) · [Cleaning log](results/milestone_1/cleaning_log.csv) · [Detailed findings](docs/MILESTONE_1_SUMMARY.md)

## Repository structure

```text
Python-Duplicate-Code-Detector/
├── data/
│   ├── raw/                   # archive stays local (ignored)
│   ├── cleaned/               # frozen pair table; local source table
│   ├── splits/                # preserved source, pair and problem splits
│   └── README.md
├── notebooks/
│   └── milestone_1/eda.ipynb  # complete notebook; saved outputs
├── results/
│   └── milestone_1/
│       ├── figures/           # 19 verified PNGs
│       ├── tables/            # computed evidence
│       └── cleaning_log.csv
├── docs/                      # data card, source/license, findings, collaboration
├── scripts/publish.py         # one-time owner publication helper
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

## Installation and reproduction

Use Python **3.12** to match the tested parser.

Windows PowerShell (from the repository root):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

macOS/Linux:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyterlab
```

1. If not already present, download the [exact Python800 archive](https://huggingface.co/datasets/qiankunmu/Project_CodeNet_Python800_and_Java250/resolve/main/Project_CodeNet_Python800.tar.gz) to `data/raw/Project_CodeNet_Python800.tar.gz`. Do not extract it; do not run the downloaded programs.
2. Confirm archive SHA-256 against [the original archive fingerprint](docs/DATASET_SOURCE.md). The notebook also checks frozen sampled-code fingerprints.
3. Open `notebooks/milestone_1/eda.ipynb` using the Python 3.12 environment, restart the kernel and run all cells in order. The notebook handles launch from the repository root or its own folder. It includes all cleaning, feature extraction and EDA steps; no separate notebook dependencies.
4. The notebook reconstructs the original source sample using frozen IDs, verifies its pair and split files, and writes regenerated tables to ignored `results/milestone_1/reproduced/` and source data to ignored `data/cleaned/cleaned_source_sample.csv`. Existing committed evidence is not overwritten.

The relocated notebook was tested in a fresh in-process Python 3.12 Jupyter kernel: 72 successful code cells, 19 byte-identical figure PNGs, unchanged training feature table, cleaning log and findings. JupyterLab is an optional notebook interface included for convenient local running.

## Progress and planned work

- **Completed:** dataset provenance, cleaning, frozen splits, feature engineering, EDA, leakage checks, data card, baseline, learning curve and saved results.
- **Remaining Milestone 1 submission item:** IEEE-format report was not available in the existing files, so no fake report is supplied. Confirm instructor approval for proxy labels and the source-code-specific interpretation of text EDA; author-disjointness is not verifiable.
- **Planned Milestone 2:** compare five candidate models (Logistic Regression, SVM, Random Forest, KNN, Gradient Boosting), use validation for model selection, then held-out test evaluation, finalize the report and any approved bonus. No Phase 2 results are claimed.
- **Collaboration:** see [branch workflow and team responsibilities](docs/COLLABORATION.md). Team names are omitted until confirmed.

## License and data integrity

See [CDLA-Permissive 2.0](docs/CDLA-Permissive-2.0.txt). The original dataset and recovered code stay local to avoid unnecessary public redistribution of programmer source. Frozen record IDs and derived numerical evidence are included. The original archive is not edited. The project contains no credentials or artificial code samples.

## Owner: one-time publication

The starter package includes the actual new Git repository and its history. Remote publication requires authentication on the owner's computer. Do not upload the ZIP file itself to GitHub.

Install Git and [GitHub CLI](https://cli.github.com/) if needed, extract the package, open a terminal in the project folder, and run:

```powershell
gh auth login --hostname github.com --git-protocol https --web
gh auth status
py scripts/publish.py
```

Choose the `MaayooMoh` account. The helper verifies the account, requires a clean main branch, refuses existing remotes/repositories, creates a new public repository, pushes main/develop and the milestone tag, and checks the remote refs, visibility and default branch. Do not retry blindly if any operation fails after creation; inspect the repository first. No credentials are placed in Git. On other platforms use `python3 scripts/publish.py`.
