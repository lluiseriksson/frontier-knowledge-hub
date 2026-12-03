# Delaunay solutions of the critical Yamabe system in four dimensions: Constructive Lean 4 Universal Weak-Coupling Positive Determinant & Synchronized-Weight Identity + Zero-Axiom Refutation

- **Original Paper:** Zhijie Chen, Juncheng Wei, Hui Yang, [arXiv:2612.03413](https://arxiv.org/abs/2612.03413)
- **Date (UTC):** 2026-12-03T17:03:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a992d711b05015aa`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_yamabe_4d_delaunay.py`](src/verify_yamabe_4d_delaunay.py), [`lean/Yamabe4dDelaunay.lean`](lean/Yamabe4dDelaunay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhijie Chen, Juncheng Wei, Hui Yang ([arXiv:2612.03413](https://arxiv.org/abs/2612.03413), *Delaunay solutions of the critical Yamabe system in four dimensions*) resolve the Chen-Lin 2015 problem: strong coupling beta >= min(mu1, mu2) forces synchronization while weak coupling admits non-synchronized Delaunay solutions.

## Our Verified Contribution

1. **Universal Weak-Coupling Positive Determinant & Synchronized-Weight Identity + Zero-Axiom Refutation (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Synchronized Equilibrium Weights & Coupling Threshold Audit (Python `0/0/0`, `a992d711b05015aa`):** exact-Q/integer verification.
