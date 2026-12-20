# Dataset card — Project CodeNet Python800

| Field | Description |
|---|---|
| Publisher | IBM Research, Project CodeNet (NeurIPS 2021) |
| Original collection | Human-written submissions to AIZU Online Judge and AtCoder; collected before the May 2021 release. The standalone benchmark does not provide per-submission dates. |
| Authenticity | Competition submissions collected by the researchers, not GitHub repositories or Kaggle. Individual authorship is not independently audited; the collection predates modern generative coding assistants. |
| Original sample | 240,000 Python programs across 800 problems, 300 programs per problem |
| Cleaning | 4,379 AST-incompatible sources and 28 cross-problem exact-code records excluded; 235,593 eligible programs |
| Frozen working sample | 10,000 programs, 200 problems and 20,000 balanced pairs |
| Format | Original UTF-8 Python source files in TAR.GZ; frozen IDs, labels, numeric features, and evidence as CSV and JSON |
| Features | Eight numeric pair features: mean/difference of characters, lines and tokens; token Jaccard and AST-node Jaccard. Seven used by the baseline after training-only VIF analysis. |
| Label 1 | Same programming problem; derived from problem IDs |
| Label 0 | Different programming problems; derived from problem IDs |
| License | Original CodeNet: [CDLA-Permissive 2.0](CDLA-Permissive-2.0.txt). |
| Split | Problem-disjoint 70/15/15; seed 42 used for original frozen selection; no resampling during reproduction. |

**Labeling protocol:** A pair is positive when both submissions belong to the same problem, otherwise negative. Keep the original IDs and labels, verify the relation and remove invalid/self/reversed duplicate pairs if present. These are benchmark-derived proxy labels, not human-annotated Type 1–4 clone labels or proofs of functional equivalence.

**Limitations:** Contest programs are not representative of all production software. Programs may use different approaches to the same task; different tasks may share algorithms. The Python800 subset has no author IDs or per-submission verdicts; author-disjointness cannot be established. The original benchmark filters near-duplicates. Parser compatibility may exclude older Python syntax. Class proportions are intentionally balanced rather than representative of natural clone prevalence.

**Ethics:** Use only for academic similarity analysis. Do not execute the source submissions, identify authors, publish unrestricted programmer source unnecessarily, or make plagiarism accusations based on model predictions. The original archive and recovered source table remain local; only benchmark record identifiers, relationships and derived results are committed. Confirm that the instructor accepts proxy labels, source-code-specific text adaptations and, if required, a small independent manual review with agreement reporting.

See [dataset source](DATASET_SOURCE.md) and [Milestone 1 summary](MILESTONE_1_SUMMARY.md).
