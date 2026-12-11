# Sweep #30343 — MAPP: Cross-Lingual Transfer through Representation Alignment with Performance-Gap Probing (`arXiv:2612.15402`, Cycle #3437)

- **Date:** 2026-12-11
- **Paper:** *MAPP: Cross-Lingual Transfer through Representation Alignment with Performance-Gap Probing*, `arXiv:2612.15402` (`Computation and Language (cs.CL)`)
- **Contribution:** [#27192 — `contributions/2026-12-11_mapp_cross_lingual_probing/NOTE.md`](../contributions/2026-12-11_mapp_cross_lingual_probing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30248` | **Verifier SHA-256:** `9266503b05f74373f48e1253d8f1b09f8f52f7b29aaf43af45d2071bb185d202`
- **Verification:** **CLEAN PASS** — `python -W error verify_mapp_cross_lingual_probing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MappCrossLingualProbing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cross-lingual alignment suites confirming exact additive language-performance gap decomposition, NLL sign alignment, and probe MSE loss 1/240
- Formalized 20 Init-only Lean 4.36.0 theorems including gap_decomposition_reconstructs, nll_gap_positive_when_low_worse, and probe_mse_term_nonneg (ALL_ZERO_BAD)
