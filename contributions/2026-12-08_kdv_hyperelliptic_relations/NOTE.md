# Korteweg-de Vries relations in the field of hyperelliptic functions (`arXiv:2612.11174`)

- **Cycle:** `#1900` | **Contrib:** `#18411` | **Sweep:** `#19907`
- **Opportunity ID:** `OPP-2026-12-08-19937`
- **Domain:** `Integrable Systems & Hyperelliptic Geometry (math.CV)`
- **Python Verifier (`-W error`):** [`verify_kdv_hyperelliptic_relations.py`](./verify_kdv_hyperelliptic_relations.py) — `CHECKS=1610`, `OVERALL: ALL PASS`, `CERT_SHA256=29c56687b61b38931723220746ba5203a9de4ed64f570c80957e75904b56591a`
- **Lean 4.36.0 Module:** [`lean/KdvHyperellipticRelations.lean`](./lean/KdvHyperellipticRelations.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives explicit higher-order differential polynomial KdV hierarchy identities wp_{1,1,1,1,j} and bilinear wp_{1,j,k} relations on Kleinian hyperelliptic sigma-function fields for all odd j,k <= 2g - 1.

- Verified 1,610 exact rational degenerate Weierstrass KdV soliton limit evaluations u_xxx = 6 u u_x, odd-index grade conservation across g=1..7, and bilinear pair telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems for homogeneous grade invariance (1+1+(2s-1))+(1+(j+k-2s-1)) = 1+j+k, odd parity preservation, and soliton coefficients (ALL_ZERO_BAD)
