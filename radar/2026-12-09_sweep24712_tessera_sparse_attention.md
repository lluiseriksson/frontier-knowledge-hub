# Sweep #24712 — Tessera: Composing Structured Sparse Attention with Calibrated Coverage for Long-Context Prefilling (`arXiv:2612.10092`, Cycle #2701)

- **Date:** 2026-12-09
- **Paper:** *Tessera: Composing Structured Sparse Attention with Calibrated Coverage for Long-Context Prefilling*, `arXiv:2612.10092` (`Computation and Language & ML, Sparse Attention Coverage Calibration (cs.CL, cs.LG)`)
- **Contribution:** [#22306 — `contributions/2026-12-09_tessera_sparse_attention/NOTE.md`](../contributions/2026-12-09_tessera_sparse_attention/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24617` | **Verifier SHA-256:** `db4b5fd0ee8c4c4914952c7e74fe4170e03c2d8e42137b43b774c769e3522010`
- **Verification:** **CLEAN PASS** — `python -W error verify_tessera_sparse_attention.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TesseraSparseAttention.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sparse attention output error identities across masked subsets and convex value bounds (<= (1 - m_i) * range(V))
- Formalized 20 Init-only Lean 4.36.0 theorems including prop_bound_cleared_denom, exact_zero_error_full_mass, and attention_convex_weights_bounds (ALL_ZERO_BAD)
