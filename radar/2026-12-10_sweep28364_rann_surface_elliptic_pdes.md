# Sweep #28364 — Quantitative Error Analysis of Randomized Neural Networks for Elliptic Surface PDEs (`arXiv:2612.08682`, Cycle #3238)

- **Date:** 2026-12-10
- **Paper:** *Quantitative Error Analysis of Randomized Neural Networks for Elliptic Surface PDEs*, `arXiv:2612.08682` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#25493 — `contributions/2026-12-10_rann_surface_elliptic_pdes/NOTE.md`](../contributions/2026-12-10_rann_surface_elliptic_pdes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28269` | **Verifier SHA-256:** `bd7f24380f1d99a90cbfcb30c20a24b8f7e81692c638c150028e3a349bf23421`
- **Verification:** **CLEAN PASS** — `python -W error verify_rann_surface_elliptic_pdes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RannSurfaceEllipticPdes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q surface-PDE suites confirming H^6 > H^{4+d/2} embedding margin, conormal unit orthogonality, and zero-mean patch stability bound 1/2 <= 3/4
- Formalized 20 Init-only Lean 4.36.0 theorems including sobolev_barron_threshold_cleared, h6_suffices_surface_dim_three, and derivative_envelope_bound (ALL_ZERO_BAD)
