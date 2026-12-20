# Milestone 1 — Verified summary and decisions

The notebook covers dataset overview, cleaning, data types, exact and reversed duplicates, label validity, outliers, train class balance, numerical and categorical distributions, target comparisons, correlation, VIF, pair plot, PCA, t-SNE, lexical counts, vocabulary growth, an embedding projection, leakage checks, a dummy/model baseline, and a learning curve. The text-script analysis is adapted to Python code.

## Results

- Raw Python programs: 240,000; eligible after cleaning: 235,593 (4,379 AST failures, 28 cross-problem hash conflicts, no missing values).
- The frozen sample: 10,000 sources and 20,000 pairs. Exactly 7,000 pairs of each class in training, and 1,500 of each class in each other partition.
- Pair checks: zero invalid labels, repeated ordered pairs, reversed pairs and self-pairs removed. Genuine equal-code positives are not penalized. IQR extremes are retained.
- Median token Jaccard: 0.308 for different-problem pairs, 0.483 for same-problem pairs. Median AST similarity: 0.500 versus 0.667. This supports using both lexical and structural features, not only length.
- Training mean characters and mean lines have correlation 0.959; removing mean characters reduces maximum VIF from 5,472.67 to 8.85. Use seven numeric predictors for the linear baseline; keep all eight for exploration.
- Two PCA components explain 66.05% of training variance. t-SNE and TF-IDF projections contain mixed-class neighborhoods.
- The training vocabulary grows from 1,237 tokens at 500 programs to 6,586 at 7,000 programs. Use a bounded, training-only TF-IDF vocabulary.
- No problem, submission ID, exact hash or formatting-normalized fingerprint crosses splits. Author-level leakage is not measurable with these data.
- Dummy validation accuracy is 0.500, macro F1 0.3333 and average precision 0.5000.
- Logistic Regression validation accuracy is 0.789, macro F1 0.7889 and average precision 0.8822. Confusion matrix: 1,146 true negatives, 354 false positives, 279 false negatives and 1,221 true positives.
- Validation learning-curve macro F1 for 20%, 40%, 60%, 80%, 100% of training data: 0.7844, 0.7868, 0.7906, 0.7909, 0.7889. The score levels off; improve representation in Milestone 2 instead of claiming that adding pairs always helps.

## Decisions for Milestone 2

Preserve the frozen problem-disjoint splits and original targets; fit all learned transforms on training data; use validation for selection, reserve test until final evaluation. Compare Logistic Regression, SVM, Random Forest, KNN and Gradient Boosting. Use macro F1 as the primary metric, supported by precision, recall, accuracy, average precision and confusion matrices. No full model comparison or test scoring has been performed.

## Evidence and remaining requirements

See the [notebook](../notebooks/milestone_1/eda.ipynb), [cleaning log](../results/milestone_1/cleaning_log.csv), [tables](../results/milestone_1/tables/), and [figures](../results/milestone_1/figures/). The original notebook was preserved as a single runnable notebook; after relocation, all 42 simplified code cells ran in a fresh in-process Jupyter kernel (Python 3.12). All 18 retained figure PNGs, the verified findings JSON, training feature table and cleaning log match the original results byte for byte. The report in the official IEEE format was not available among the existing project files, so no fictitious report is included. Instructor approval may still be needed for proxy labels, adapted text-language analysis, and manual annotation/agreement if required.
