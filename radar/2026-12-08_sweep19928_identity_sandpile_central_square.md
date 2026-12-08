# Sweep #19928 — On the central square of constant height of the identity sandpile in square boxes with wired boundary conditions (`arXiv:2612.11003`, Cycle #1921)

- **Date:** 2026-12-08
- **Paper:** *On the central square of constant height of the identity sandpile in square boxes with wired boundary conditions*, `arXiv:2612.11003` (`Discrete Probability & Abelian Sandpiles (math.PR)`)
- **Contribution:** [#18432 — `contributions/2026-12-08_identity_sandpile_central_square/NOTE.md`](../contributions/2026-12-08_identity_sandpile_central_square/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19958` | **Verifier SHA-256:** `45baf337bba69b4d5e98a2e2b82078a63ae938bf2e9254c699cfe363620cea9a`
- **Verification:** **CLEAN PASS** — `python -W error verify_identity_sandpile_central_square.py` -> `CHECKS=975`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IdentitySandpileCentralSquare.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 975 exact-Z identity sandpile relaxations e_m + e_m -> e_m on wired Q_m boxes (m=1..5) with full D_4 symmetry and parabolic Laplacian invariants
- Formalized 20 Init-only Lean 4.36.0 theorems for toppling conservation, parabolic 2D Laplacian Delta(i^2+j^2)=4, and discrete diagonal concavity (ALL_ZERO_BAD)
