# Structure-preserving approximations of a combustion model with finite-time blow-up (`arXiv:2612.08714`)

- **Cycle:** `#3228` | **Contrib:** `#25483` | **Sweep:** `#28354`
- **Opportunity ID:** `OPP-2026-12-10-28259`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_combustion_blowup_spss.py`](./verify_combustion_blowup_spss.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7263692657be1cd43c9407413ae7940441a32bf608c09451ca8b136a52b0f9c3`
- **Lean 4.36.0 Module:** [`CombustionBlowupSpss.lean`](./CombustionBlowupSpss.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete Dirichlet Laplacian Metzler off-diagonal nonnegativity prop:metzler, exact reaction semigroup flow in y = exp(-w) up to blow-up T* = 5/2 ns:odesol, and strict M-matrix diagonal dominance.

- Verified 3 exact-Q combustion-PDE suites confirming Metzler Dirichlet Laplacian, exact reaction semigroup composition, and SPSS M-matrix positivity/monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including reaction_semigroup_flow, dirichlet_interior_row_zero, and dirichlet_boundary_row_nonpos (ALL_ZERO_BAD)
