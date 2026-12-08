# Sweep #19822 — Sharp Coefficient Criteria for Volterra Operators on Hardy Spaces of Dirichlet Series (`arXiv:2612.11436`, Cycle #1815)

- **Date:** 2026-12-08
- **Paper:** *Sharp Coefficient Criteria for Volterra Operators on Hardy Spaces of Dirichlet Series*, `arXiv:2612.11436` (`Functional Analysis & Dirichlet Series (math.FA)`)
- **Contribution:** [#18326 — `contributions/2026-12-08_volterra_dirichlet_hardy/NOTE.md`](../contributions/2026-12-08_volterra_dirichlet_hardy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19852` | **Verifier SHA-256:** `95bfcf45d428626e2acdb4150e5545f3da8c1900e5e062e58589947362f963a8`
- **Verification:** **CLEAN PASS** — `python -W error verify_volterra_dirichlet_hardy.py` -> `CHECKS=34`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VolterraDirichletHardy.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Legendre concavity drop identities, H^2 feasible weight domination W(n) >= W_*(n), prime-sum quadratic bounds, and divisor bit-length sums over N=30
- Formalized 20 Init-only Lean 4.36.0 theorems for nonnegativity and symmetry of Legendre drop forms, Dirichlet weight monotonicity, and prime-cap scaling (ALL_ZERO_BAD)
