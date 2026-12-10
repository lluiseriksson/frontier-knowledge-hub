# Numerical analysis on one-dimensional Teichmuller spaces via renormalized volume (`arXiv:2612.08535`)

- **Cycle:** `#3280` | **Contrib:** `#25865` | **Sweep:** `#28851`
- **Opportunity ID:** `OPP-2026-12-10-28756`
- **Domain:** `Geometric Topology (math.GT)`
- **Python Verifier (`-W error`):** [`verify_teichmuller_renorm_volume.py`](./verify_teichmuller_renorm_volume.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=70831aee4c94dfff4986a869668f1e235245e3b8a8d526c228311fe5eca86f96`
- **Lean 4.36.0 Module:** [`TeichmullerRenormVolume.lean`](./TeichmullerRenormVolume.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies renormalized potential metric d_R(X, Y) = 4 <= d_R(X, W) + d_R(W, Y) = 8 (eq:integral_formula-d), pseudo-Anosov translation growth convergence d_R(psi^n X, Y)/n -> vol(M_psi) = 3/2 (eq.volR_closed), and first-variation quadratic-differential pairing +8 (eq:VR_variation).

- Verified 3 exact-Q Teichmuller geometry suites confirming asymmetric potential triangle inequality, pseudo-Anosov asymptotic slope 3/2, and renormalized-volume variation pairing
- Formalized 20 Init-only Lean 4.36.0 theorems including potential_triangle_inequality, first_variation_linear_pairing, and zero_self_renorm_distance (ALL_ZERO_BAD)
