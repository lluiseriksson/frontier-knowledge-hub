# Exclusive vector-meson photoproduction in heavy-ion collisions with Sherpa (`arXiv:2612.11036`)

- **Cycle:** `#2313` | **Contrib:** `#19659` | **Sweep:** `#21655`
- **Opportunity ID:** `OPP-2026-12-09-21685`
- **Domain:** `Ultraperipheral Collisions & Weizsacker-Williams Flux (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_photonuclear_ww_flux_bounds.py`](./verify_photonuclear_ww_flux_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f3b1f099894b20ac2943a370a65fc4e47da112b1e1c76b474269a4c9be68a41c`
- **Lean 4.36.0 Module:** [`lean/PhotonuclearWwFluxBounds.lean`](./lean/PhotonuclearWwFluxBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Weizsacker-Williams photon flux symmetry f(x) = f(u-x) and exact quadratic envelope 4*x*(u - x) = u^2 - (u - 2*x)^2 <= u^2.

- Verified 3 exact-Q pointlike Weizsacker-Williams flux evaluations confirming x*(1-x) <= 1/4 saturation at x = 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems including wwMaxGap_factored, wwFlux4_le_u_sq, and wwFlux_symm (ALL_ZERO_BAD)
