# formal-papers-2026: Nesterov's Accelerated Gradient Finds the Minimum-Norm Dual Point (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Sakabe), [github:google-deepmind/formal-papers-2026/2602.08618](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08618)
- **Date (UTC):** 2026-12-16T21:58:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95012fa1ed1aaf71`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nesterov_dual_min_norm.py`](src/verify_gdm_nesterov_dual_min_norm.py), [`lean/GdmNesterovDualMinNorm.lean`](lean/GdmNesterovDualMinNorm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.08618](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08618)) formalizes Sakabe's proof that Nesterov's accelerated gradient for unbounded convex functions finds the minimum-norm point in the dual space in Lean 4.

## Our Verified Contribution

1. **Universal Accelerated-Dual Norm-Minimization Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Nesterov Dual Minimum-Norm Audit (Python `0/0/0`, `95012fa1ed1aaf71`):** exact rational/integer audit.
