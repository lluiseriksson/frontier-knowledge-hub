# Sublinear Thin-Film Rupture Asymptotics (`arXiv:2612.11577`)

- **Cycle:** `#1774` | **Contrib:** `#17945` | **Sweep:** `#19336`
- **Opportunity ID:** `OPP-2026-12-08-19366`
- **Domain:** `Partial Differential Equations & Fluid Mechanics (math.AP)`
- **Python Verifier (`-W error`):** [`verify_thin_film_rupture_sublinear.py`](./verify_thin_film_rupture_sublinear.py) — `CHECKS=11`, `OVERALL: ALL PASS`, `CERT_SHA256=f59a3110aee29a52f0d259c6af1b478893e0b25f6da925c65387c0732a2274ee`
- **Lean 4.36.0 Module:** [`lean/ThinFilmRuptureSublinear.lean`](./lean/ThinFilmRuptureSublinear.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives exact rational rupture exponents beta = min(3 - 2n, 2n/(1-n)) with regime crossover factorization at n = 1/2, subleading separation 4 - 2n > 2, and RG rate alpha = 2(1-n)/5.

- Verified exact rational rupture exponent branches below/above n = 1/2, positive subleading gaps, parabolic lower envelopes, and RG contraction rates
- Formalized 20 Init-only Lean 4.36.0 theorems covering crossover factorization (3-2n)(1-n) - 2n = (2n-1)(n-3), parabolic positivity, and contraction inequalities (ALL_ZERO_BAD)
