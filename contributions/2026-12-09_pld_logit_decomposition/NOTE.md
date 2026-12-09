# PLD-Prune: Training-Free Visual Token Reduction via Pseudo-Label-Guided Logit Decomposition (`arXiv:2612.10826`)

- **Cycle:** `#2403` | **Contrib:** `#20529` | **Sweep:** `#22635`
- **Opportunity ID:** `OPP-2026-12-09-22225`
- **Domain:** `Training-Free Visual Token Pruning & Logit Decomposition (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_pld_logit_decomposition.py`](./verify_pld_logit_decomposition.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4f9e9875bcb5ffa395f3900ced3581e62001c1d2fa336ac2368be9f5971269e0`
- **Lean 4.36.0 Module:** [`lean/PldLogitDecomposition.lean`](./lean/PldLogitDecomposition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact additive residual-attention logit decomposition, pruning perturbation bound <= dropped L1, and saliency simplex conservation.

- Verified 3 exact-Q additive logit pruning error, grid-saliency simplex mass, and residual-stream telescoping checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dropGap_eq_tokDrop, prunedLogit_le_full, and logitSplit_cancel_neg (ALL_ZERO_BAD)
