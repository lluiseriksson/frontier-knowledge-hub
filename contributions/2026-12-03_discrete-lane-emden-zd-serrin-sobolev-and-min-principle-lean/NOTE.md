# Failure of Subcritical Liouville Property for Lane-Emden on Z^d: Constructive Lean 4 All-d >= 3 Serrin/Sobolev Hierarchy, Discrete Minimum Principle & Edge Dirichlet PSD

- **Original Paper:** Nicolas Garay & Jorge Novoa, [arXiv:2612.03397](https://arxiv.org/abs/2612.03397)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f0af8ca1bb2df8a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_discrete_lane_emden_zd.py`](src/verify_discrete_lane_emden_zd.py), [`lean/DiscreteLaneEmdenZd.lean`](lean/DiscreteLaneEmdenZd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas Garay and Jorge Novoa ([arXiv:2612.03397](https://arxiv.org/abs/2612.03397), *Failure of the subcritical Liouville property for the Lane-Emden equation on `Z^d`*) study positive entire solutions of `-Delta_{Z^d} u = u^p` on `Z^d` (`d >= 3, p > 1`) relative to the Serrin exponent `p_S = d/(d - 2)` and Sobolev exponent `p_c = (d + 2)/(d - 2)`, proving sharp subcritical Liouville failure regimes.

## Our Verified Contribution

1. **All-`d >= 3` Serrin/Sobolev Strict Hierarchy, Universal Discrete Strict Minimum Principle & Edge Dirichlet PSD Identity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) universal all-`d >= 3` ordering `1 < p_S(d) = d/(d - 2) < p_c(d) = (d + 2)/(d - 2) <= 5` and strict monotone decrease of both `p_S(d)` and `p_c(d)` in `d`; (b) universal discrete strict minimum principle for ANY finite neighbor list (`u_0 <= y` for all `y in nbrs` forces `(-Delta u)(x) = |nbrs|*u_0 - sum(nbrs) <= 0`, contradicting `-Delta u = u^p > 0`!); and (c) exact edge Dirichlet identity `a*(a - b) + b*(b - a) = (a - b)^2 >= 0` certifying PSD of `-Delta_{Z^d}`.
2. **Exact `d = 3..30` Exponent Audit & 3D Cubic Lattice `[0..2]^3` Dirichlet Form Audit (Python `0/0/0`):** Verifies `p_c(d) - p_S(d) = 2/(d - 2)` across `d = 3..30`, exact Dirichlet energy `sum u*(-Delta u) == sum_e (u_i - u_j)^2 >= 0` across 10 exact rational fields on `[0..2]^3` (27 vertices, 54 edges), and the interior minimum obstruction.
