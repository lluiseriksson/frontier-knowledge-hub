# Sweep #20673 — Multiplicative renormalization of the quark-sector Schwinger-Dyson equations (`arXiv:2612.11234`, Cycle #2221)

- **Date:** 2026-12-08
- **Paper:** *Multiplicative renormalization of the quark-sector Schwinger-Dyson equations*, `arXiv:2612.11234` (`Schwinger-Dyson QCD Renormalization & Landau Projector (hep-ph, hep-lat, hep-th)`)
- **Contribution:** [#18887 — `contributions/2026-12-08_qcd_transverse_projector_momentum/NOTE.md`](../contributions/2026-12-08_qcd_transverse_projector_momentum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20703` | **Verifier SHA-256:** `ccd35cf8b600b0947bc736c999be657505a341dc58f7f88e4c686e29855562a1`
- **Verification:** **CLEAN PASS** — `python -W error verify_qcd_transverse_projector_momentum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QcdTransverseProjectorMomentum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Euclidean 4-momentum projections confirming P^2 = P, q . P(v) = 0, and Pythagorean orthogonal energy decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including transv_dot_zero, proj_idem_1, and pv1_longitudinal_zero (ALL_ZERO_BAD)
