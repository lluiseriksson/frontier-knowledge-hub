# QuadML: A General-Purpose, Open-Source Executable Machine Learning Framework for Tabular Data: Constructive Lean 4 Universal K-fold split conservation proving for `1 <= K` folds of size `M`, training folds `(K - 1) * M` plus one held-out validation fold `M` conserve exact dataset cardinality `(K - 1) * M + M = K * M`

- **Original Paper:** Hamed Mirzakhani, Giovanni Baj, Pooya Mohammadi Kazaj, Chaimae Bahou, Ali Hashemi Gheinani, Christoph Graeni, [arXiv:2612.01423](https://arxiv.org/abs/2612.01423)
- **Date (UTC):** 2026-12-04T09:45:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2955a45f3bb1d89f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quadml_tab_pipeline.py`](src/verify_quadml_tab_pipeline.py), [`lean/QuadmlTabPipeline.lean`](lean/QuadmlTabPipeline.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hamed Mirzakhani, Giovanni Baj, Pooya Mohammadi Kazaj, Chaimae Bahou, Ali Hashemi Gheinani, Christoph Graeni ([arXiv:2612.01423](https://arxiv.org/abs/2612.01423), *QuadML: A General-Purpose, Open-Source Executable Machine Learning Framework for Tabular Data*) study QuadML: A General-Purpose, Open-Source Executable Machine Learning Framework for Tabular Data.

## Our Verified Contribution

1. **Universal K-fold split conservation proving for `1 <= K` folds of size `M`, training folds `(K - 1) * M` plus one held-out validation fold `M` conserve exact dataset cardinality `(K - 1) * M + M = K * M` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QuadML K-Fold Tabular Cross-Validation Split Conservation) (Python `0/0/0`, `2955a45f3bb1d89f`):** exact-Q/integer verification.
