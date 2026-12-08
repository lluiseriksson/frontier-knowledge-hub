# A matrix-free differentiable framework for soft elastohydrodynamic lubrication (`arXiv:2612.11544`)

- **Cycle:** `#2047` | **Contrib:** `#18558` | **Sweep:** `#20054`
- **Opportunity ID:** `OPP-2026-12-08-20084`
- **Domain:** `Soft Elastohydrodynamics & Finite-Volume PDEs (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_soft_ehl_harmonic_reynolds_flux.py`](./verify_soft_ehl_harmonic_reynolds_flux.py) — `CHECKS=50`, `OVERALL: ALL PASS`, `CERT_SHA256=e3760ae9c70c74551bef6957a488315e7798bd0f84c73a208f5a8be0f554a63e`
- **Lean 4.36.0 Module:** [`lean/SoftEhlHarmonicReynoldsFlux.lean`](./lean/SoftEhlHarmonicReynoldsFlux.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies harmonic face mobility HM-AM inequality min(h^3) <= m_e <= AM(h^3), 2D finite-volume flux telescoping, and symmetric compliance inner products.

- Verified 50 exact-Q harmonic-mean mobilities, conservative 2D divergence telescoping, and symmetric single-layer compliance pairings
- Formalized 20 Init-only Lean 4.36.0 theorems including hmAmGapNum_diag, flux_telescoping_three, and compliance_symm_pair (ALL_ZERO_BAD)
