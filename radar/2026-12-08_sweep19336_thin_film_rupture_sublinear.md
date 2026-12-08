# Sweep #19336 — Sublinear Thin-Film Rupture Asymptotics (`arXiv:2612.11577`, Cycle #1774)

- **Date:** 2026-12-08
- **Paper:** *Sublinear Thin-Film Rupture Asymptotics*, `arXiv:2612.11577` (`Partial Differential Equations & Fluid Mechanics (math.AP)`)
- **Contribution:** [#17945 — `contributions/2026-12-08_thin_film_rupture_sublinear/NOTE.md`](../contributions/2026-12-08_thin_film_rupture_sublinear/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19366` | **Verifier SHA-256:** `f59a3110aee29a52f0d259c6af1b478893e0b25f6da925c65387c0732a2274ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_thin_film_rupture_sublinear.py` -> `CHECKS=11`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ThinFilmRuptureSublinear.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact rational rupture exponent branches below/above n = 1/2, positive subleading gaps, parabolic lower envelopes, and RG contraction rates
- Formalized 20 Init-only Lean 4.36.0 theorems covering crossover factorization (3-2n)(1-n) - 2n = (2n-1)(n-3), parabolic positivity, and contraction inequalities (ALL_ZERO_BAD)
