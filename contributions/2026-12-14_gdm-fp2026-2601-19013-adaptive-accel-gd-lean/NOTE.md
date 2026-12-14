# formal-papers-2026: Adaptive Accelerated Gradient Descent for Convex Optimization (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Xu-Chen), [github:google-deepmind/formal-papers-2026/2601.19013](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19013)
- **Date (UTC):** 2026-12-14T04:23:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c494f95a63a46157`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_adaptive_accel_gd.py`](src/verify_gdm_adaptive_accel_gd.py), [`lean/GdmAdaptiveAccelGd.lean`](lean/GdmAdaptiveAccelGd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.19013](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19013)) formalizes Xu and Chen's adaptive accelerated gradient descent methods in Lean 4.

## Our Verified Contribution

1. **Universal Lyapunov-Momentum Stepsize Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Adaptive Accelerated GD Audit (Python `0/0/0`, `c494f95a63a46157`):** exact rational/integer audit.
