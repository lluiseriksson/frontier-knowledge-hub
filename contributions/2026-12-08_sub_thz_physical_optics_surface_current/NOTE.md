# Countering Scattering Using Near-Field Structured Beams at Sub-Terahertz Frequencies (`arXiv:2612.11399`)

- **Cycle:** `#2189` | **Contrib:** `#18855` | **Sweep:** `#20641`
- **Opportunity ID:** `OPP-2026-12-08-20671`
- **Domain:** `Sub-THz Electromagnetics & Physical Optics Scattering (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_sub_thz_physical_optics_surface_current.py`](./verify_sub_thz_physical_optics_surface_current.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=41c488a64f60216bb3189c12befc9f8af5e525429e647f092a988fc1742a81b8`
- **Lean 4.36.0 Module:** [`lean/SubThzPhysicalOpticsSurfaceCurrent.lean`](./lean/SubThzPhysicalOpticsSurfaceCurrent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Physical Optics surface current orthogonality n_hat . J_s = 0 and rough-surface unit-normal squared length 1 + h'(x)^2 >= 1.

- Verified 3 exact-Q 3D physical-optics cross-product surface currents checking normal and magnetic orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including poCurrDotNorm_zero, normDotTan_zero, and normSq2D_ge_one (ALL_ZERO_BAD)
