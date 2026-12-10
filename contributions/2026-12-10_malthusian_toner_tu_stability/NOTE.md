# Global existence and asymptotic stability of the ordered state for the Malthusian Toner-Tu model (`arXiv:2612.09482`)

- **Cycle:** `#2934` | **Contrib:** `#24079` | **Sweep:** `#26725`
- **Opportunity ID:** `OPP-2026-12-10-26630`
- **Domain:** `Nonlinear PDEs & Active Matter Hydrodynamics (math.AP)`
- **Python Verifier (`-W error`):** [`verify_toner_tu_stability.py`](./verify_toner_tu_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=88fdc4f8ed828d832a2dcfa6966dad6749f080759e2186cce00ef47071d57885`
- **Lean 4.36.0 Module:** [`MalthusianTonerTuStability.lean`](./MalthusianTonerTuStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact perturbation algebra eq:P_intro around the ordered state v_S = sqrt(alpha/beta) e_d, exact dimensionless scaling eq:scaling collapsing (alpha,beta,D) to (1,1,1), and critical L^p-L^r heat decay exponents lem:heat.

- Verified 3 exact-Q suites covering 3D perturbation polynomials, scaling laws, and 3D Kato-Fujita criticality alpha(d/2, d) + 1/2 = 1
- Formalized 20 Init-only Lean 4.36.0 theorems including toner_tu_norm_sq_expand, toner_tu_horizontal_damp_identity, and toner_tu_longitudinal_damp_identity (ALL_ZERO_BAD)
