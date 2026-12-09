# ACMAudio: Navigating Reference-Induced Desynchronization in Audio-Conditioned Video-to-Audio Generation (`arXiv:2612.10648`)

- **Cycle:** `#2499` | **Contrib:** `#21004` | **Sweep:** `#23175`
- **Opportunity ID:** `OPP-2026-12-09-22701`
- **Domain:** `Audio-Conditioned Flow Matching & Classifier-Free Guidance (cs.SD)`
- **Python Verifier (`-W error`):** [`verify_cfm_classifier_free_guidance.py`](./verify_cfm_classifier_free_guidance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=38c3e6df4b33da36036fb76db2e5864a81f3e87e7a1d81f3c70dda90a7345fce`
- **Lean 4.36.0 Module:** [`lean/CfmClassifierFreeGuidance.lean`](./lean/CfmClassifierFreeGuidance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CFG affine extrapolation v0 + s*(v1-v0) = (1-s)*v0 + s*v1, constant straight-path CFM derivative x1 - x0, and composite REPA loss bounds.

- Verified 3 exact-Q classifier-free guidance affine equivalence, linear CFM velocity constancy, and REPA auxiliary loss monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cfg_affine_equiv, flow_path_diff, and flow_path_monotone_t (ALL_ZERO_BAD)
