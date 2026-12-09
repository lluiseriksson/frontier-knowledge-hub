# Analytical maximum growth rates of the Parametric Instabilities of Alfven waves within the CGL model (`arXiv:2612.10643`)

- **Cycle:** `#2500` | **Contrib:** `#21005` | **Sweep:** `#23176`
- **Opportunity ID:** `OPP-2026-12-09-22702`
- **Domain:** `Astrophysical Plasma Physics & CGL Alfven Parametric Instabilities (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_alfven_cgl_parametric_growth.py`](./verify_alfven_cgl_parametric_growth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5daaa59afc69b2902976d2cee2e51587f6acc15cdb7130573d0e886594b4bfc7`
- **Lean 4.36.0 Module:** [`lean/AlfvenCglParametricGrowth.lean`](./lean/AlfvenCglParametricGrowth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CGL pump wave omega_0 = v_a0*k_0, acoustic factor 1 + B_perp^2*xi/3, sideband gap 2*omega_0, and branch root factorization.

- Verified 3 exact-Q CGL effective sound speed, three-wave resonance matching, and normalized dispersion root checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sideband_gap, cgl_aniso_ge_base, and acoustic_root_vanishes (ALL_ZERO_BAD)
