# Sweep #20072 — LLM agents refine a single-site water model (`arXiv:2612.11592`, Cycle #2065)

- **Date:** 2026-12-08
- **Paper:** *LLM agents refine a single-site water model*, `arXiv:2612.11592` (`Molecular Potential Reweighting & Kish Effective Sample Size (cs.AI)`)
- **Contribution:** [#18576 — `contributions/2026-12-08_water_model_kish_effective_sample/NOTE.md`](../contributions/2026-12-08_water_model_kish_effective_sample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20102` | **Verifier SHA-256:** `d51b2c8248c1f219943216c984a12aab329e83300e76d78f579c4a7f640beab8`
- **Verification:** **CLEAN PASS** — `python -W error verify_water_model_kish_effective_sample.py` -> `CHECKS=9`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WaterModelKishEffectiveSample.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 9 exact-Q Boltzmann reweighting Kish ratios in [1/N, 1] and clamped tetrahedral coordination gates
- Formalized 20 Init-only Lean 4.36.0 theorems including kish_two_gap, kish_num2_le_den2, and coordPos_anti (ALL_ZERO_BAD)
