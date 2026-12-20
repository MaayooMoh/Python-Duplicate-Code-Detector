# Data layout

- [raw/](raw/README.md): exact Python800 archive, locally supplied or downloaded. Ignored by Git.
- `cleaned/pairs.csv`: original 20,000 frozen pair IDs, partition labels, source IDs and problem IDs; binary `similarity_label`.
- `cleaned/cleaned_source_sample.csv`: full 10,000 source records (including original code), recovered locally by the notebook; ignored by Git.
- `splits/problem_split_indices.csv`: 200 problem IDs and their original partitions.
- `splits/pair_split_indices.csv`: 20,000 pair IDs and original partitions.
- `splits/frozen_source_ids.csv`: original sample order, problem/submission IDs, SHA-256 code fingerprints and partitions. No source code or author identities.
- `splits/SHA256SUMS.txt`: frozen-input checksums (paths relative to repository root).

The pairs and original split files are unchanged. The source ID manifest is extracted from the original cleaned sample; it does not create new samples. The notebook checks the archive against these records, and never overwrites the original frozen inputs.

| Split | Problems | Sources | Label 0 | Label 1 | Total pairs |
|---|---:|---:|---:|---:|---:|
| Train | 140 | 7,000 | 7,000 | 7,000 | 14,000 |
| Validation | 30 | 1,500 | 1,500 | 1,500 | 3,000 |
| Test | 30 | 1,500 | 1,500 | 1,500 | 3,000 |

Join the two source IDs in each pair with `submission_id` in the recovered source table to access authentic Python code. IDs, hashes, problem IDs and split information are metadata, not model predictors.

Original source and terms: [Dataset documentation](../docs/DATASET_SOURCE.md), [CDLA license](../docs/CDLA-Permissive-2.0.txt).
