# Sweep #26725 — Global existence and asymptotic stability of the ordered state for the Malthusian Toner-Tu model (`arXiv:2612.09482`, Cycle #2934)

- **Date:** 2026-12-10
- **Paper:** *Global existence and asymptotic stability of the ordered state for the Malthusian Toner-Tu model*, `arXiv:2612.09482` (`Nonlinear PDEs & Active Matter Hydrodynamics (math.AP)`)
- **Contribution:** [#24079 — `contributions/2026-12-10_malthusian_toner_tu_stability/NOTE.md`](../contributions/2026-12-10_malthusian_toner_tu_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26630` | **Verifier SHA-256:** `88fdc4f8ed828d832a2dcfa6966dad6749f080759e2186cce00ef47071d57885`
- **Verification:** **CLEAN PASS** — `python -W error verify_toner_tu_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MalthusianTonerTuStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3D perturbation polynomials, scaling laws, and 3D Kato-Fujita criticality alpha(d/2, d) + 1/2 = 1
- Formalized 20 Init-only Lean 4.36.0 theorems including toner_tu_norm_sq_expand, toner_tu_horizontal_damp_identity, and toner_tu_longitudinal_damp_identity (ALL_ZERO_BAD)
