# Sweep #26730 — Nonlinear tests of independence for circular time series (`arXiv:2612.09471`, Cycle #2939)

- **Date:** 2026-12-10
- **Paper:** *Nonlinear tests of independence for circular time series*, `arXiv:2612.09471` (`Mathematical Statistics & Circular Data (stat.ME; stat.CO)`)
- **Contribution:** [#24084 — `contributions/2026-12-10_circular_independence_tests/NOTE.md`](../contributions/2026-12-10_circular_independence_tests/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26635` | **Verifier SHA-256:** `0de953b636912016350678d4b007d8eb5295bd6ac906dccdf93e8bf6c6886794`
- **Verification:** **CLEAN PASS** — `python -W error verify_circular_independence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CircularIndependenceTests.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q contingency/torus suites covering 2x2 CQA determinant bounds, wraparound arc lengths 2*w, and phase-coupled lag detection
- Formalized 20 Init-only Lean 4.36.0 theorems including contingency_det_identity, circular_arc_len_nonwrap, and circular_arc_len_wrap (ALL_ZERO_BAD)
