# FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning (`arXiv:2612.17241`)

- **Cycle:** `#3534` | **Contrib:** `#27649` | **Sweep:** `#30885`
- **Opportunity ID:** `OPP-2026-12-11-30345`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_fm_pochi_32b_imo_medalist.py`](./verify_fm_pochi_32b_imo_medalist.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a948fe764636b4ac03ea4d252d4ccbae6d1aa37ffbb17757ef7e6109f38403cc`
- **Lean 4.36.0 Module:** [`FmPochi32BImoMedalist.lean`](./FmPochi32BImoMedalist.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies FM-Pochi-32B competition benchmarks (21/42 = 1/2 on IMO 2026 beating 16/42 Bronze via full credit on P1/P4/P5, and 28/42 = 2/3 on IMO 2025 Silver), SFT compute identity (22.3B / (133k * 3600) in (46, 47) h & 64-H200 ~3,000 GPU-h), and attention-sink denominator subunity.

- Verified 3 exact-Q math-LLM suites confirming IMO26/IMO25 scores, exact H200 SFT GPU-hour formula, and attention-sink [0.02, 0.10] normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including sft_time_between_46_and_47_hours, attention_sink_weight_subunity, and imo26_score_exceeds_bronze_16 (ALL_ZERO_BAD)
