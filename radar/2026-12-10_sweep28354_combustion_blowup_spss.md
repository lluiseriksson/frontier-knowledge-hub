# Sweep #28354 — Structure-preserving approximations of a combustion model with finite-time blow-up (`arXiv:2612.08714`, Cycle #3228)

- **Date:** 2026-12-10
- **Paper:** *Structure-preserving approximations of a combustion model with finite-time blow-up*, `arXiv:2612.08714` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#25483 — `contributions/2026-12-10_combustion_blowup_spss/NOTE.md`](../contributions/2026-12-10_combustion_blowup_spss/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28259` | **Verifier SHA-256:** `7263692657be1cd43c9407413ae7940441a32bf608c09451ca8b136a52b0f9c3`
- **Verification:** **CLEAN PASS** — `python -W error verify_combustion_blowup_spss.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CombustionBlowupSpss.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q combustion-PDE suites confirming Metzler Dirichlet Laplacian, exact reaction semigroup composition, and SPSS M-matrix positivity/monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including reaction_semigroup_flow, dirichlet_interior_row_zero, and dirichlet_boundary_row_nonpos (ALL_ZERO_BAD)
