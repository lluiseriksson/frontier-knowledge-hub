# Where the Weights Are: Embedding-Aware Pruning, Distillation, and Quantization of BiLSTM Sentiment Classifiers for CPU Deployment (`arXiv:2612.11281`)

- **Cycle:** `#2197` | **Contrib:** `#18863` | **Sweep:** `#20649`
- **Opportunity ID:** `OPP-2026-12-08-20679`
- **Domain:** `Compressed BiLSTM Parameterization & Quantization (cs.LG, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_bilstm_iterative_pruning_sparsity.py`](./verify_bilstm_iterative_pruning_sparsity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c2ae087ab1380f7a5ebca31be28d0059561090c7c3192379bee7a36cf819db15`
- **Lean 4.36.0 Module:** [`lean/BilstmIterativePruningSparsity.lean`](./lean/BilstmIterativePruningSparsity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies BiLSTM parameter decomposition N(V) = 64V + 174209, iterative pruning complement recurrence, and symmetric int8 clamping.

- Verified 3 exact-Q iterative magnitude pruning schedules confirming remaining-density telescoping and int8 clamp bounds [-127, 127]
- Formalized 20 Init-only Lean 4.36.0 theorems including bilstmParams_exact, densRem_eq_complement, and maskSquare_idem (ALL_ZERO_BAD)
