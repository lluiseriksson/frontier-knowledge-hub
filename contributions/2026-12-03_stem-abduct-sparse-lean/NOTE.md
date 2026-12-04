# STEM: Active Abductive Reasoning for Long-Horizon Sparse State Evolution via Spatio-Temporal Episodic Memory: Constructive Lean 4 Universal asynchronous-observation telescoping proving consecutive inter-snapshot delays `(t1 - t0) + (t2 - t1) + (t3 - t2)` across sparse timestamps `t0 <= t1 <= t2 <= t3` sum identically to total horizon `t3 - t0`

- **Original Paper:** Han Wu, Hongyu Chen, Hongyan Zhang, [arXiv:2612.03803](https://arxiv.org/abs/2612.03803)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05955e586b705724`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stem_abduct_sparse.py`](src/verify_stem_abduct_sparse.py), [`lean/StemAbductSparse.lean`](lean/StemAbductSparse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Han Wu, Hongyu Chen, Hongyan Zhang ([arXiv:2612.03803](https://arxiv.org/abs/2612.03803), *STEM: Active Abductive Reasoning for Long-Horizon Sparse State Evolution via Spatio-Temporal Episodic Memory*) study STEM: Active Abductive Reasoning for Long-Horizon Sparse State Evolution via Spatio-Temporal Episodic Memory.

## Our Verified Contribution

1. **Universal asynchronous-observation telescoping proving consecutive inter-snapshot delays `(t1 - t0) + (t2 - t1) + (t3 - t2)` across sparse timestamps `t0 <= t1 <= t2 <= t3` sum identically to total horizon `t3 - t0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (STEM Sparse Asynchronous Snapshot Temporal-Gap Telescoping Identity) (Python `0/0/0`, `05955e586b705724`):** exact-Q/integer verification.
