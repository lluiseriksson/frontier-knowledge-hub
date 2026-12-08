# LTV-GPT: A Generative Framework for Any-Horizon Customer Lifetime Value Prediction (`arXiv:2612.11153`)

- **Cycle:** `#2267` | **Contrib:** `#19203` | **Sweep:** `#21164`
- **Opportunity ID:** `OPP-2026-12-08-21194`
- **Domain:** `Generative Customer LTV & Ordinal Survival Decoding (cs.IR, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_ltv_gpt_ordinal_survival_telescoping.py`](./verify_ltv_gpt_ordinal_survival_telescoping.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9452db1590a3082b1835cc70479ca208955b1ce41135a6d7aed1f2f56c6c016a`
- **Lean 4.36.0 Module:** [`lean/LtvGptOrdinalSurvivalTelescoping.lean`](./lean/LtvGptOrdinalSurvivalTelescoping.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ordinal survival hazard telescoping sum p_k = S_{k-1} - S_k, tail conservation sum(p_k) + S_K = 1, and any-horizon spend monotonicity.

- Verified 3 exact-Q multi-bin ordinal hazard cascades confirming tail-sum unity and zero-absorption states
- Formalized 20 Init-only Lean 4.36.0 theorems including binProb_tail_conservation, binProb_telescope_3, and ltvCum3_mono_step2 (ALL_ZERO_BAD)
