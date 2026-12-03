# Characterization of Equal-Entanglement Subspaces: Constructive Lean 4 Convex-Roof Constancy, Parthasarathy Segre Identity & Real-vs-Complex EE Dichotomy

- **Original Paper:** Jingyan Liu, Ming-Jing Zhao, Lin Chen & Yue Sun, [arXiv:2612.03033](https://arxiv.org/abs/2612.03033)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c6f21e0cf9f8c6f`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_equal_entanglement_subspaces.py`](src/verify_equal_entanglement_subspaces.py), [`lean/EqualEntanglementSubspaces.lean`](lean/EqualEntanglementSubspaces.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingyan Liu, Ming-Jing Zhao, Lin Chen, and Yue Sun ([arXiv:2612.03033](https://arxiv.org/abs/2612.03033), *Characterization of equal-entanglement subspaces*) introduce equal-entanglement (EE) subspaces in which every pure state has identical entanglement, classify all EE subspaces in `C^2 x C^n` and `C^3 x C^3`, and prove constancy and additivity of convex-roof entanglement measures for mixed states supported on EE subspaces.

## Our Verified Contribution

1. **Convex-Roof Constancy, Parthasarathy Segre Identity & Real-vs-Complex EE Dichotomy (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) universal convex-roof constancy on EE subspaces: for ANY finite ensemble weight list `ps`, `sum_i (p_i * e_0) = (sum_i p_i) * e_0`; (b) exact Parthasarathy / Segre codimension identity `(d1 - 1)*(d2 - 1) + (d1 + d2 - 1) = d1 * d2` for ALL `d1, d2 >= 1` (capping complex CES dimension at `1` in `C^2 x C^2`, `2` in `C^2 x C^3`, `4` in `C^3 x C^3`); and (c) exact real-vs-complex EE dichotomy: `M(a, b) = [[a, b], [-b, a]]` has constant `C = 1` over `R^2 x R^2`, breaks to separable `det = 0` at `(1, i)` over `C^2 x C^2`, while `M(a, b) = [[a, 0, b, 0], [0, a, 0, b]]` gives a genuine 2D complex maximally-entangled EE subspace in `C^2 x C^4`!
2. **324-Case Parthasarathy, Real/Complex EE & Convex-Roof Audit (Python `0/0/0`):** Audits `81` Segre identities, `80` real 2D EE states, `63` complex `C^2 x C^4` 2D EE states (`rho_A = (1/2) I_2`), and `100` convex-roof mixtures.
