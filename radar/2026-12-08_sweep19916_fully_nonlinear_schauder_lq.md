# Sweep #19916 — Sharp gradient estimates and pointwise Schauder-type estimates for degenerate or singular fully nonlinear elliptic equations with L^q data (`arXiv:2612.11097`, Cycle #1909)

- **Date:** 2026-12-08
- **Paper:** *Sharp gradient estimates and pointwise Schauder-type estimates for degenerate or singular fully nonlinear elliptic equations with L^q data*, `arXiv:2612.11097` (`Fully Nonlinear Elliptic PDEs (math.AP)`)
- **Contribution:** [#18420 — `contributions/2026-12-08_fully_nonlinear_schauder_lq/NOTE.md`](../contributions/2026-12-08_fully_nonlinear_schauder_lq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19946` | **Verifier SHA-256:** `0156d787ce2448dca27fd05882832e4d96cf429423804dd086bfd44bd2fe4287`
- **Verification:** **CLEAN PASS** — `python -W error verify_fully_nonlinear_schauder_lq.py` -> `CHECKS=127`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FullyNonlinearSchauderLq.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q degenerate/singular exponent laws across q > n and mu in [-1/2, 2], C^{2,eps} threshold equivalence theta > mu + n/q, and Pucci duality P^-(M) = -P^+(-M)
- Formalized 20 Init-only Lean 4.36.0 theorems for the bi-implication (1 + theta - nq) > 1 + mu <-> theta > mu + nq and Pucci operator duality (ALL_ZERO_BAD)
