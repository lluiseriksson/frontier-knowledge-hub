# Tabular-Language Predictor: Empowering LLMs with Tabular In-Context Learning (`arXiv:2612.11190`)

- **Cycle:** `#2264` | **Contrib:** `#19200` | **Sweep:** `#21161`
- **Opportunity ID:** `OPP-2026-12-08-21191`
- **Domain:** `Tabular In-Context Learning & Structural Causal Models (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_tabular_scm_token_embedding_shift.py`](./verify_tabular_scm_token_embedding_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6f96745d451c7bdc7fdc31379b7c37db7f503e558b2bb900696978a073b4cc1d`
- **Lean 4.36.0 Module:** [`lean/TabularScmTokenEmbeddingShift.lean`](./lean/TabularScmTokenEmbeddingShift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies additive tabular view-embedding invariance b1^(v) - b2^(v) = g(h1) - g(h2), quadratic separation invariance, and view monotonicity.

- Verified 3 exact-Q tabular view-embedding shifts confirming exact pairwise Euclidean separation invariance under e_v
- Formalized 20 Init-only Lean 4.36.0 theorems including viewTok_diff_cancel, viewDiffSq_invar_e, and viewDiffSq_scale (ALL_ZERO_BAD)
