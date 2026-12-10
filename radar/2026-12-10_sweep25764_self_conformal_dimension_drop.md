# Sweep #25764 — Arbitrary dimension drop of self-conformal attractors on the line (`arXiv:2612.09661`, Cycle #2863)

- **Date:** 2026-12-10
- **Paper:** *Arbitrary dimension drop of self-conformal attractors on the line*, `arXiv:2612.09661` (`Dynamical Systems & Fractal Geometry, Self-Conformal IFS (math.DS)`)
- **Contribution:** [#23253 — `contributions/2026-12-10_self_conformal_dimension_drop/NOTE.md`](../contributions/2026-12-10_self_conformal_dimension_drop/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25669` | **Verifier SHA-256:** `fe09fb75183f6801efe0a4e143ac6de2a9089756fcaca86bc2d1f18610806995`
- **Verification:** **CLEAN PASS** — `python -W error verify_self_conformal_drop.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SelfConformalDimDrop.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering eq:wordChoice amplification, binomial eq:pressureUpper bounds across k=1..4, and power contraction gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including pressure_budget_iff, binomial_k2_split, and contraction_pow_monotone (ALL_ZERO_BAD)
