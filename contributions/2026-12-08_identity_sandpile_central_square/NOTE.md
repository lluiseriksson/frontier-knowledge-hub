# On the central square of constant height of the identity sandpile in square boxes with wired boundary conditions (`arXiv:2612.11003`)

- **Cycle:** `#1921` | **Contrib:** `#18432` | **Sweep:** `#19928`
- **Opportunity ID:** `OPP-2026-12-08-19958`
- **Domain:** `Discrete Probability & Abelian Sandpiles (math.PR)`
- **Python Verifier (`-W error`):** [`verify_identity_sandpile_central_square.py`](./verify_identity_sandpile_central_square.py) — `CHECKS=975`, `OVERALL: ALL PASS`, `CERT_SHA256=45baf337bba69b4d5e98a2e2b82078a63ae938bf2e9254c699cfe363620cea9a`
- **Lean 4.36.0 Module:** [`lean/IdentitySandpileCentralSquare.lean`](./lean/IdentitySandpileCentralSquare.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes a macroscopic central height-2 plateau e_m = 2 via discrete Laplacian comparison, quadratic odometer bounds -Cm^2 <= u_m <= 0, and angular/diagonal concavity.

- Verified 975 exact-Z identity sandpile relaxations e_m + e_m -> e_m on wired Q_m boxes (m=1..5) with full D_4 symmetry and parabolic Laplacian invariants
- Formalized 20 Init-only Lean 4.36.0 theorems for toppling conservation, parabolic 2D Laplacian Delta(i^2+j^2)=4, and discrete diagonal concavity (ALL_ZERO_BAD)
