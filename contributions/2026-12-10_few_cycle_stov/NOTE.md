# Propagation of Few-Cycle Spatiotemporal Optical Vortices (`arXiv:2612.09041`)

- **Cycle:** `#3103` | **Contrib:** `#24993` | **Sweep:** `#27784`
- **Opportunity ID:** `OPP-2026-12-10-27689`
- **Domain:** `Optics (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_few_cycle_stov.py`](./verify_few_cycle_stov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9f9d054990ad01eb68060ecafd62b687c9881d202ba266f3e5ff6d9e6728f16d`
- **Lean 4.36.0 Module:** [`FewCycleSTOV.lean`](./FewCycleSTOV.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hermite polynomial recursion & parity H_l(-u)=(-1)^l H_l(u) eq:SSOV, Gaussian beam parameter waist/Gouy norm identity eq:propagated_spect, and vortex core null eq:STOV.

- Verified 3 exact-Q spatiotemporal optical vortex suites confirming Hermite recurrence up to l=5, Gaussian waist-plus-curvature norm conservation, and core intensity vanishing at origin
- Formalized 20 Init-only Lean 4.36.0 theorems including hermite_three_recurrence, beam_waist_pos_at_prop, and vortex_core_modulus_nonneg (ALL_ZERO_BAD)
