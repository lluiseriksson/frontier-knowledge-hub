# Semantically Descriptive Similarity: Constructive Lean 4 Universal Normalized-Similarity Monotonicity proving shared semantic descriptors `s1 <= s2 <= U` satisfy `s1 * U <= s2 * U <= U * U` and non-negative dissimilarity complement `U - s2 <= U - s1`

- **Original Paper:** Oskar Hovmøller Dinesen, Christian Gram Kalhauge, [arXiv:2612.05851](https://arxiv.org/abs/2612.05851)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`587346e62120517b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sem_desc_sim.py`](src/verify_sem_desc_sim.py), [`lean/SemDescSim.lean`](lean/SemDescSim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oskar Hovmøller Dinesen, Christian Gram Kalhauge ([arXiv:2612.05851](https://arxiv.org/abs/2612.05851), *Semantically Descriptive Similarity*) study Semantically Descriptive Similarity.

## Our Verified Contribution

1. **Universal Normalized-Similarity Monotonicity proving shared semantic descriptors `s1 <= s2 <= U` satisfy `s1 * U <= s2 * U <= U * U` and non-negative dissimilarity complement `U - s2 <= U - s1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Semantically Descriptive Similarity Order-Preservation & Unit Bound) (Python `0/0/0`, `587346e62120517b`):** exact-Q/integer verification.
