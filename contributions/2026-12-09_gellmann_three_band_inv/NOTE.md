# Arbitrary Rotational Symmetry and High-Order van Hove Saddles in Three-Band Models (`arXiv:2612.10983`)

- **Cycle:** `#2335` | **Contrib:** `#20071` | **Sweep:** `#22122`
- **Opportunity ID:** `OPP-2026-12-09-22152`
- **Domain:** `Three-Band Gell-Mann Hamiltonians & van Hove Saddles (cond-mat.mtrl-sci, cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_gellmann_three_band_inv.py`](./verify_gellmann_three_band_inv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=017b1484f0e84ab38fc69eb247ef33ebb99540e283a5e9265d8302d2d82f754f`
- **Lean 4.36.0 Module:** [`lean/GellMannThreeBandInv.lean`](./lean/GellMannThreeBandInv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3-band SU(3) Gell-Mann matrix determinant flux-M independence det(H) = d3*(d5^2 - d7^2) + 2*d1*d5*d7 and SO(2) orbital norm conservation.

- Verified 3 exact-Q three-band Gell-Mann Hamiltonians confirming zero trace, flux-independent real determinant, and exact SO(2) rotation invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including detH_scale, rotNorm_orthogonal, and trH2_nonneg (ALL_ZERO_BAD)
