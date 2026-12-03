# Exact M5-Brane Index I (Instanton Nested Young Diagrams): Constructive Lean 4 Hook-Length & Content Conjugation Symmetries + Zero-Axiom [] Plancherel n=1..5 Kernel

- **Original Paper:** Mathew Bullimore & Rishi Mouland, [arXiv:2612.04212](https://arxiv.org/abs/2612.04212)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf039760fb7a60a8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_m5_instanton_nested_young.py`](src/verify_m5_instanton_nested_young.py), [`lean/M5InstantonNestedYoung.lean`](lean/M5InstantonNestedYoung.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mathew Bullimore and Rishi Mouland ([arXiv:2612.04212](https://arxiv.org/abs/2612.04212), *The Exact M5-brane Index I: Instanton Formula*) propose an exact instanton formula for the 6d N=(2,0) M5-brane superconformal index on `S^1 x S^5` as a sum over sequences of `N` nested Young diagrams weighted by explicit rational hook-length functions.

## Our Verified Contribution

1. **Universal Hook-Length Conjugation Symmetry, Content Antisymmetry & Zero-Axiom `[]` Plancherel `n=1..5` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `leg + arm + 1 = arm + leg + 1`, `(i - j) + (j - i) = 0`, and certifies exact Plancherel sum-of-squares `sum (dim V_lambda)^2 = n!` for `n = 1..5` with zero axioms.
2. **Exact Plancherel `n=1..6`, Self-Conjugate Content-Zero (`10` Partitions) & Nested 2-Tuple Young Diagram Counting Audit (Python `0/0/0`):** computes exact nested pairs `[1, 1, 3, 5, 10, 16]` for `|mu|+|lam| <= 5` and verifies Frame-Robinson-Thrall hook-length invariance under conjugation.
