# Sweep #19985 — Gradient descent algorithm for lower-level constrained bilevel optimisation (`arXiv:2612.11217`, Cycle #1978)

- **Date:** 2026-12-08
- **Paper:** *Gradient descent algorithm for lower-level constrained bilevel optimisation*, `arXiv:2612.11217` (`Optimization, Control & Constrained Bilevel Learning (math.OC)`)
- **Contribution:** [#18489 — `contributions/2026-12-08_bilevel_constrained_hypergradient/NOTE.md`](../contributions/2026-12-08_bilevel_constrained_hypergradient/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20015` | **Verifier SHA-256:** `11133f7d0deca78360f05735e6b10ac4e5b81dfbea3cd97e141520abe84501be`
- **Verification:** **CLEAN PASS** — `python -W error verify_bilevel_constrained_hypergradient.py` -> `CHECKS=19`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BilevelConstrainedHypergradient.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 19 exact-Q Dempe-Dutta piecewise KKT hypergradients (4x - 2), 3x3 inverse-perturbation norm bounds, and NCP min(a,b)=0 laws
- Formalized 20 Init-only Lean 4.36.0 theorems including dempeDuttaGrad_pos_above_one, hypergrad1D_neg_ax, and gdStepMargin_pos (ALL_ZERO_BAD)
