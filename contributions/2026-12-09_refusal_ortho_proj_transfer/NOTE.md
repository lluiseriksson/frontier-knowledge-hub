# Cross-model Refusal Transfer (`arXiv:2612.11053`)

- **Cycle:** `#2300` | **Contrib:** `#19646` | **Sweep:** `#21642`
- **Opportunity ID:** `OPP-2026-12-09-21672`
- **Domain:** `Cross-Model Refusal Steering & Orthogonal Subspaces (cs.AI, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_refusal_ortho_proj_transfer.py`](./verify_refusal_ortho_proj_transfer.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dbe8ccfbe498602bf3b359dcc8a538811c668884ff2821e8cbe1acc0c30ba837`
- **Lean 4.36.0 Module:** [`lean/RefusalOrthoProjTransfer.lean`](./lean/RefusalOrthoProjTransfer.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gram-Schmidt refusal orthogonal projection u_perp = normR*v - <v,r>*r, exact cross-product representation (r2*omega, -r1*omega), and orthogonality <u_perp, r> = 0.

- Verified 3 exact-Q Gram-Schmidt refusal vector orthogonal projections and Pythagorean norm splits
- Formalized 20 Init-only Lean 4.36.0 theorems including projResX_eq_cross, projRes_ortho_r, and projRes_norm_eq (ALL_ZERO_BAD)
