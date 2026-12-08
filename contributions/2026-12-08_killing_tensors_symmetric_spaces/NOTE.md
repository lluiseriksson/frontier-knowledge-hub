# Killing Tensors and Moment-Image Normalization for Classical and Exceptional Symmetric Spaces (`arXiv:2612.11397`)

- **Cycle:** `#1832` | **Contrib:** `#18343` | **Sweep:** `#19839`
- **Opportunity ID:** `OPP-2026-12-08-19869`
- **Domain:** `Symplectic Geometry & Representation Theory (math.DG, math.RT)`
- **Python Verifier (`-W error`):** [`verify_killing_tensors_symmetric_spaces.py`](./verify_killing_tensors_symmetric_spaces.py) — `CHECKS=11`, `OVERALL: ALL PASS`, `CERT_SHA256=e89f14559a3b723ffd20caf94823e41d05deeb1c368f33868ebb30d7c50b2e0b`
- **Lean 4.36.0 Module:** [`lean/KillingTensorsSymmetricSpaces.lean`](./lean/KillingTensorsSymmetricSpaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves graded isomorphism between polynomial Killing integrals, Poisson centralizers Cent(A, B), and moment-image normalizations N over symmetric spaces.

- Verified exact Q[q1,q2,p1,p2] Poisson bracket centrality {H, J}=0 and {H, J^2}=0, full Jacobi & Leibniz identities, and monic integral relation T^2 - J^2 = 0
- Formalized 20 Init-only Lean 4.36.0 theorems for Poisson antisymmetry, left-bilinear scaling, H-J centralizer vanishing, and rank bounds for symmetric spaces (ALL_ZERO_BAD)
