# IMALCast: Intensity-Aware Multimodal Alignment Learning for Heavy-Rainfall Nowcasting (`arXiv:2612.10714`)

- **Cycle:** `#2463` | **Contrib:** `#20968` | **Sweep:** `#23139`
- **Opportunity ID:** `OPP-2026-12-09-22665`
- **Domain:** `Multimodal Meteorological Nowcasting Losses & Binary Skill Scores (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_csi_binary_overlap_score.py`](./verify_csi_binary_overlap_score.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a64d86c6846745bf96ae502c5d868328016a97d957b05bbd5468f0cc3f1a54f6`
- **Lean 4.36.0 Module:** [`lean/CsiBinaryOverlapScore.lean`](./lean/CsiBinaryOverlapScore.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Critical Success Index algebraic decomposition (1 + sum(B-Bh)^2/sum B*Bh)^-1 = TP/(TP+FP+FN), WMAE >= MAE dominance, and cosine loss PSD.

- Verified 3 exact-Q CSI binary overlap identity, intensity-weighted MAE >= MAE, and spatial cosine Cauchy-Schwarz checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bin_sym_diff_split, wmae_two_sum_dominates, and csi_tp_pos_den_pos (ALL_ZERO_BAD)
