# Sweep #23706 — The Missing Certificate: Sparse Sinkhorn for Semi-Relaxed Optimal Transport (`arXiv:2612.10410`, Cycle #2585)

- **Date:** 2026-12-09
- **Paper:** *The Missing Certificate: Sparse Sinkhorn for Semi-Relaxed Optimal Transport*, `arXiv:2612.10410` (`Optimal Transport, Sparse Sinkhorn & Semi-Relaxed OT Certificates (cs.LG, stat.CO)`)
- **Contribution:** [#21475 — `contributions/2026-12-09_sparse_sinkhorn_srot/NOTE.md`](../contributions/2026-12-09_sparse_sinkhorn_srot/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23611` | **Verifier SHA-256:** `a053963bf2fb33c8eac8fbb139e6f7855c311d123f6bae38f9c5ccd4dd9ddfba`
- **Verification:** **CLEAN PASS** — `python -W error verify_sparse_sinkhorn_srot.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SparseSinkhornSrot.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SROT sampling exponent bounds, row-marginal feasibility, and KL rational tangent convexity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including alpha_strict_below_half, srot_obj_nonneg, and sparsification_denom_pos (ALL_ZERO_BAD)
