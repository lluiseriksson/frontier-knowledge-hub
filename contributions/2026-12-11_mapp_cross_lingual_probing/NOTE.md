# MAPP: Cross-Lingual Transfer through Representation Alignment with Performance-Gap Probing (`arXiv:2612.15402`)

- **Cycle:** `#3437` | **Contrib:** `#27192` | **Sweep:** `#30343`
- **Opportunity ID:** `OPP-2026-12-11-30248`
- **Domain:** `Computation and Language (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_mapp_cross_lingual_probing.py`](./verify_mapp_cross_lingual_probing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9266503b05f74373f48e1253d8f1b09f8f52f7b29aaf43af45d2071bb185d202`
- **Lean 4.36.0 Module:** [`MappCrossLingualProbing.lean`](./MappCrossLingualProbing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact cross-lingual representation gap decomposition h_h^B - h_l^B = d_lang + d_perf preserving output-language identity (eq:gap-decomposition, eq:deltas), normalized NLL performance-gap sign characterization (eq:gap), and nonlinear probe regression MSE loss (eq:probe-regression).

- Verified 3 exact-Q cross-lingual alignment suites confirming exact additive language-performance gap decomposition, NLL sign alignment, and probe MSE loss 1/240
- Formalized 20 Init-only Lean 4.36.0 theorems including gap_decomposition_reconstructs, nll_gap_positive_when_low_worse, and probe_mse_term_nonneg (ALL_ZERO_BAD)
