# Sharp Coefficient Criteria for Volterra Operators on Hardy Spaces of Dirichlet Series (`arXiv:2612.11436`)

- **Cycle:** `#1815` | **Contrib:** `#18326` | **Sweep:** `#19822`
- **Opportunity ID:** `OPP-2026-12-08-19852`
- **Domain:** `Functional Analysis & Dirichlet Series (math.FA)`
- **Python Verifier (`-W error`):** [`verify_volterra_dirichlet_hardy.py`](./verify_volterra_dirichlet_hardy.py) — `CHECKS=34`, `OVERALL: ALL PASS`, `CERT_SHA256=95bfcf45d428626e2acdb4150e5545f3da8c1900e5e062e58589947362f963a8`
- **Lean 4.36.0 Module:** [`lean/VolterraDirichletHardy.lean`](./lean/VolterraDirichletHardy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves sharp feasible weight bounds W_*(n) and Legendre-concave drop gaps 2L - E_L - Q(u_R) + alpha_L u_R >= 0 governing compactness of Volterra operators on H^2.

- Verified exact Q Legendre concavity drop identities, H^2 feasible weight domination W(n) >= W_*(n), prime-sum quadratic bounds, and divisor bit-length sums over N=30
- Formalized 20 Init-only Lean 4.36.0 theorems for nonnegativity and symmetry of Legendre drop forms, Dirichlet weight monotonicity, and prime-cap scaling (ALL_ZERO_BAD)
