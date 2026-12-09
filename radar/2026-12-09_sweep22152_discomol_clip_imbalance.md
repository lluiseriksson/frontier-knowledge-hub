# Sweep #22152 — DiscoMol: A Novel Meta-Learning Framework for Discovering Training Rules of Molecular Property Predictors (`arXiv:2612.10898`, Cycle #2365)

- **Date:** 2026-12-09
- **Paper:** *DiscoMol: A Novel Meta-Learning Framework for Discovering Training Rules of Molecular Property Predictors*, `arXiv:2612.10898` (`Molecular Property Meta-Learning RL Clip & Reward Surrogates (cs.LG, cs.AI)`)
- **Contribution:** [#20101 — `contributions/2026-12-09_discomol_clip_imbalance/NOTE.md`](../contributions/2026-12-09_discomol_clip_imbalance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22182` | **Verifier SHA-256:** `91b9c90f82e40bd704b64fd25820059191f8a5b020d3d6c5cc490d9b61660a83`
- **Verification:** **CLEAN PASS** — `python -W error verify_discomol_clip_imbalance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiscoMolClipImbalance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q action clip idempotence, class imbalance ratio, and rational Pade reward surrogate certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including clipUnit_idempotent, min2_le_max2, and rewMargin_le_pos (ALL_ZERO_BAD)
