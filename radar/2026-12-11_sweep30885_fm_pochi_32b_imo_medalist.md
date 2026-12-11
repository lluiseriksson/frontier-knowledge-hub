# Sweep #30885 — FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning (`arXiv:2612.17241`, Cycle #3534)

- **Date:** 2026-12-11
- **Paper:** *FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning*, `arXiv:2612.17241` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#27649 — `contributions/2026-12-11_fm_pochi_32b_imo_medalist/NOTE.md`](../contributions/2026-12-11_fm_pochi_32b_imo_medalist/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30345` | **Verifier SHA-256:** `a948fe764636b4ac03ea4d252d4ccbae6d1aa37ffbb17757ef7e6109f38403cc`
- **Verification:** **CLEAN PASS** — `python -W error verify_fm_pochi_32b_imo_medalist.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FmPochi32BImoMedalist.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q math-LLM suites confirming IMO26/IMO25 scores, exact H200 SFT GPU-hour formula, and attention-sink [0.02, 0.10] normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including sft_time_between_46_and_47_hours, attention_sink_weight_subunity, and imo26_score_exceeds_bronze_16 (ALL_ZERO_BAD)
