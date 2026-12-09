# Scalable joint learning of shared and state-specific directed networks from multi-state count data (`arXiv:2612.10244`)

- **Cycle:** `#2641` | **Contrib:** `#21876` | **Sweep:** `#24207`
- **Opportunity ID:** `OPP-2026-12-09-24112`
- **Domain:** `Machine Learning & Graphical Models (stat.ML, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_latent_backbone_sparse_median.py`](./verify_latent_backbone_sparse_median.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1bbda1cd61ff01e659ad87553b23046c0501dc7f3ac5286432758898edc650b7`
- **Lean 4.36.0 Module:** [`lean/LatentBackboneSparseMedian.lean`](./lean/LatentBackboneSparseMedian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies prop:backbone-allocation sparse L1 median shrinkage c* = 0 when lam_W0 > s*lam_Delta, KKT median allocation, and delta reconstruction.

- Verified 3 exact-Q sparse backbone shrinkage threshold, weighted L1 KKT breakpoint optimality (c* = 1/4), and state delta reconstruction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including shrinkage_margin_two_states, shrinkage_zero_optimal, and shrinkage_strict_unique (ALL_ZERO_BAD)
