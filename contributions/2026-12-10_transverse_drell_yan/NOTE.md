# The Transversely Polarized Drell-Yan Process at Next-to-Next-to-Leading Order in QCD (`arXiv:2612.09045`)

- **Cycle:** `#3100` | **Contrib:** `#24990` | **Sweep:** `#27781`
- **Opportunity ID:** `OPP-2026-12-10-27686`
- **Domain:** `High Energy Physics - Phenomenology / Theory (hep-ph; hep-th)`
- **Python Verifier (`-W error`):** [`verify_transverse_drell_yan.py`](./verify_transverse_drell_yan.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5163b07ff29abd10721c3f7349d38d4c1a06fb66ba78899ddf9a0e52ba6751bc`
- **Lean 4.36.0 Module:** [`TransverseDrellYan.lean`](./TransverseDrellYan.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies massless Drell-Yan Mandelstam identity s+t+u=0 and p_T^2 = tu/s, transverse spin projector trace cancellation eq:projector, and NNLO expansion monotonicity eq:expansion.

- Verified 3 exact-Q Minkowski 4-momentum & spin-projector suites confirming exact azimuthal trace vanishing, Mandelstam AM-GM tu <= s^2/4, and NNLO perturbative ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including mandelstam_am_gm_cleared, mandelstam_s_sq_bound, and projector_trace_vanishes (ALL_ZERO_BAD)
