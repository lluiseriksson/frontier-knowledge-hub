# Sweep #27827 — Interior Lipschitz estimates for a class of degenerate elliptic equations (`arXiv:2612.08925`, Cycle #3146)

- **Date:** 2026-12-10
- **Paper:** *Interior Lipschitz estimates for a class of degenerate elliptic equations*, `arXiv:2612.08925` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25036 — `contributions/2026-12-10_degenerate_elliptic_lipschitz/NOTE.md`](../contributions/2026-12-10_degenerate_elliptic_lipschitz/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27732` | **Verifier SHA-256:** `6fd001a7e75e3439ea81e884050352dbce0959c56667f8f7e5b1aff617c088cd`
- **Verification:** **CLEAN PASS** — `python -W error verify_degenerate_elliptic_lipschitz.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DegenerateEllipticLipschitz.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q degenerate-elliptic viscosity suites confirming weighted eigenvalue trace ordering, gap-block matrix separation, and R -> c*R Lipschitz scaling invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including partial_trace_two_monotone, sharp_criterion_aext_pos, and viscosity_sandwich_nonneg (ALL_ZERO_BAD)
