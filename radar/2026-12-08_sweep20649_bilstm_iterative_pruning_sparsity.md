# Sweep #20649 — Where the Weights Are: Embedding-Aware Pruning, Distillation, and Quantization of BiLSTM Sentiment Classifiers for CPU Deployment (`arXiv:2612.11281`, Cycle #2197)

- **Date:** 2026-12-08
- **Paper:** *Where the Weights Are: Embedding-Aware Pruning, Distillation, and Quantization of BiLSTM Sentiment Classifiers for CPU Deployment*, `arXiv:2612.11281` (`Compressed BiLSTM Parameterization & Quantization (cs.LG, cs.CL)`)
- **Contribution:** [#18863 — `contributions/2026-12-08_bilstm_iterative_pruning_sparsity/NOTE.md`](../contributions/2026-12-08_bilstm_iterative_pruning_sparsity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20679` | **Verifier SHA-256:** `c2ae087ab1380f7a5ebca31be28d0059561090c7c3192379bee7a36cf819db15`
- **Verification:** **CLEAN PASS** — `python -W error verify_bilstm_iterative_pruning_sparsity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BilstmIterativePruningSparsity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q iterative magnitude pruning schedules confirming remaining-density telescoping and int8 clamp bounds [-127, 127]
- Formalized 20 Init-only Lean 4.36.0 theorems including bilstmParams_exact, densRem_eq_complement, and maskSquare_idem (ALL_ZERO_BAD)
