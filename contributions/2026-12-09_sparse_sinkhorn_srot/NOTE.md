# The Missing Certificate: Sparse Sinkhorn for Semi-Relaxed Optimal Transport (`arXiv:2612.10410`)

- **Cycle:** `#2585` | **Contrib:** `#21475` | **Sweep:** `#23706`
- **Opportunity ID:** `OPP-2026-12-09-23611`
- **Domain:** `Optimal Transport, Sparse Sinkhorn & Semi-Relaxed OT Certificates (cs.LG, stat.CO)`
- **Python Verifier (`-W error`):** [`verify_sparse_sinkhorn_srot.py`](./verify_sparse_sinkhorn_srot.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a053963bf2fb33c8eac8fbb139e6f7855c311d123f6bae38f9c5ccd4dd9ddfba`
- **Lean 4.36.0 Module:** [`lean/SparseSinkhornSrot.lean`](./lean/SparseSinkhornSrot.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SROT sampling weight alpha(tau) = tau/(1+2tau) in [0, 1/2), row-marginal transport conservation T*1 = a, and KL convexity lower bound.

- Verified 3 exact-Q SROT sampling exponent bounds, row-marginal feasibility, and KL rational tangent convexity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including alpha_strict_below_half, srot_obj_nonneg, and sparsification_denom_pos (ALL_ZERO_BAD)
