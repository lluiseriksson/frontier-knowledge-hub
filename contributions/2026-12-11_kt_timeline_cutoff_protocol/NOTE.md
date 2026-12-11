# Random Splits Overstate Knowledge Tracing (`arXiv:2612.17303`)

- **Cycle:** `#3483` | **Contrib:** `#27238` | **Sweep:** `#30389`
- **Opportunity ID:** `OPP-2026-12-11-30294`
- **Domain:** `Machine Learning (cs.LG); Computers and Society (cs.CY)`
- **Python Verifier (`-W error`):** [`verify_kt_timeline_cutoff_protocol.py`](./verify_kt_timeline_cutoff_protocol.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b49df3b35e9168f0b42a86f4feca8da73b76eaa7d72d515ba5e75ba70c7f1fc8`
- **Lean 4.36.0 Module:** [`KtTimelineCutoffProtocol.lean`](./KtTimelineCutoffProtocol.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies KT-Timeline S - G AUC inflation table across 5 benchmarks x 3 cutoffs x 5 models (74/75 positive gaps, 0.5..7.2 pp general & +11.9 pp unseen AS2017 items, 17/25 pairs from temporal shift), and Kendall tau = 1/2 (C=21, D=7 over C(8,2)=28 pairs) on NeurIPS tasks.

- Verified 3 exact-Q leakage-audit suites confirming 74/75 positive temporal AUC inflation gaps, 17/25 shift attribution, and Kendall tau = 1/2 across 8 models
- Formalized 20 Init-only Lean 4.36.0 theorems including total_protocol_gaps_75, kendall_tau_half_exact, and rank_reversal_pair_inversion (ALL_ZERO_BAD)
