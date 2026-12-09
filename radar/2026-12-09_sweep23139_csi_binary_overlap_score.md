# Sweep #23139 — IMALCast: Intensity-Aware Multimodal Alignment Learning for Heavy-Rainfall Nowcasting (`arXiv:2612.10714`, Cycle #2463)

- **Date:** 2026-12-09
- **Paper:** *IMALCast: Intensity-Aware Multimodal Alignment Learning for Heavy-Rainfall Nowcasting*, `arXiv:2612.10714` (`Multimodal Meteorological Nowcasting Losses & Binary Skill Scores (cs.LG)`)
- **Contribution:** [#20968 — `contributions/2026-12-09_csi_binary_overlap_score/NOTE.md`](../contributions/2026-12-09_csi_binary_overlap_score/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22665` | **Verifier SHA-256:** `a64d86c6846745bf96ae502c5d868328016a97d957b05bbd5468f0cc3f1a54f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_csi_binary_overlap_score.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CsiBinaryOverlapScore.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q CSI binary overlap identity, intensity-weighted MAE >= MAE, and spatial cosine Cauchy-Schwarz checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bin_sym_diff_split, wmae_two_sum_dominates, and csi_tp_pos_den_pos (ALL_ZERO_BAD)
