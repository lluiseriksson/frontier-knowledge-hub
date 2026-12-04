# Reliable evaluation for small molecule machine learning: Constructive Lean 4 Universal scaffold-split conservation proving disjoint molecular train `tr`, validation `va`, and test `te` splits conserve dataset size across any merge grouping (`(tr + va) + te = tr + (va + te)`)

- **Original Paper:** Leopold Brinkmann, Rayk Kretzschmar, Jonas A. Emmert, Gordan Prastalo, Alberto Dalla Tomba, Fleming Kretschmer, [arXiv:2612.01328](https://arxiv.org/abs/2612.01328)
- **Date (UTC):** 2026-12-04T09:45:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82920694bf32b4c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_smallmol_eval_split.py`](src/verify_smallmol_eval_split.py), [`lean/SmallmolEvalSplit.lean`](lean/SmallmolEvalSplit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leopold Brinkmann, Rayk Kretzschmar, Jonas A. Emmert, Gordan Prastalo, Alberto Dalla Tomba, Fleming Kretschmer ([arXiv:2612.01328](https://arxiv.org/abs/2612.01328), *Reliable evaluation for small molecule machine learning*) study Reliable evaluation for small molecule machine learning.

## Our Verified Contribution

1. **Universal scaffold-split conservation proving disjoint molecular train `tr`, validation `va`, and test `te` splits conserve dataset size across any merge grouping (`(tr + va) + te = tr + (va + te)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Small-Molecule ML Disjoint Train-Val-Test Scaffold-Split Conservation) (Python `0/0/0`, `82920694bf32b4c4`):** exact-Q/integer verification.
