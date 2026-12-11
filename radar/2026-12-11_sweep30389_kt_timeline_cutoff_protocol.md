# Sweep #30389 — Random Splits Overstate Knowledge Tracing (`arXiv:2612.17303`, Cycle #3483)

- **Date:** 2026-12-11
- **Paper:** *Random Splits Overstate Knowledge Tracing*, `arXiv:2612.17303` (`Machine Learning (cs.LG); Computers and Society (cs.CY)`)
- **Contribution:** [#27238 — `contributions/2026-12-11_kt_timeline_cutoff_protocol/NOTE.md`](../contributions/2026-12-11_kt_timeline_cutoff_protocol/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30294` | **Verifier SHA-256:** `b49df3b35e9168f0b42a86f4feca8da73b76eaa7d72d515ba5e75ba70c7f1fc8`
- **Verification:** **CLEAN PASS** — `python -W error verify_kt_timeline_cutoff_protocol.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KtTimelineCutoffProtocol.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q leakage-audit suites confirming 74/75 positive temporal AUC inflation gaps, 17/25 shift attribution, and Kendall tau = 1/2 across 8 models
- Formalized 20 Init-only Lean 4.36.0 theorems including total_protocol_gaps_75, kendall_tau_half_exact, and rank_reversal_pair_inversion (ALL_ZERO_BAD)
