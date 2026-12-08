# Sweep #18707 — Bidirectional DPO Calibration & Near-Ceiling Headroom Bounds in Prompts (`arXiv:2612.09781`, Cycle #1590)

- **Date:** 2026-12-08
- **Paper:** *Past the Plateau: Offline Optimization of Already-Strong Prompts*, `arXiv:2612.09781` (`LLM Preference Optimization, Calibration & Prompt Engineering (cs.CL, cs.LG)`)
- **Contribution:** [#17440 — `contributions/2026-12-08_prompt_dpo_plateau_calibration/NOTE.md`](../contributions/2026-12-08_prompt_dpo_plateau_calibration/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18737` | **Lemma ID:** `LEM-2026-12-08-333316949`
- **Verification:** **CLEAN PASS** — python -W error verify_prompt_dpo_plateau_calibration.py -> CHECKS=23/23, OVERALL: ALL PASS; lean -DwarningAsError=true PromptDpoPlateauCalibration.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `658d6b2cb8c32ad575d52576962cf3371ab3c27ad37b8079adf33146b44550a6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q confusion-matrix verification proving unilateral strictness/leniency lowers macro-F1 while bidirectional calibration lifts both PASS-F1 and FAIL-F1
Exact rational DPO gradient monotonicity -beta/(1+Z) < 0 and benchmark comparison confirming contrastive DPO (0.4030) beats SFT ablation (0.3486) and best-of-20 dev overfitting
Exact offline budget factorization 27*10*25 = 6,750 calls and single-pass static prompt compression 4,176 -> 4,071 tokens
