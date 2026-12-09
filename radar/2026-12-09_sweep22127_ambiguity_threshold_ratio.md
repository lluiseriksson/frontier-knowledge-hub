# Sweep #22127 — Whose Threshold? Ambiguity Aversion, Medical Testing, and Preventive Care under Health Insurance (`arXiv:2612.10970`, Cycle #2340)

- **Date:** 2026-12-09
- **Paper:** *Whose Threshold? Ambiguity Aversion, Medical Testing, and Preventive Care under Health Insurance*, `arXiv:2612.10970` (`Health Economics & Ambiguity Aversion Thresholds (econ.GN)`)
- **Contribution:** [#20076 — `contributions/2026-12-09_ambiguity_threshold_ratio/NOTE.md`](../contributions/2026-12-09_ambiguity_threshold_ratio/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22157` | **Verifier SHA-256:** `d421fc01ef164ed2368463da6a56457dfcf45c5a062a1216ea2cf63dfbd00e6f`
- **Verification:** **CLEAN PASS** — `python -W error verify_ambiguity_threshold_ratio.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AmbiguityThresholdRatio.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ambiguity threshold ratios confirming (0, 1] enclosure and scale-shift invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including threshNum_plus_gap, thresh_shift_invariance_num, and thresh_cross_mono (ALL_ZERO_BAD)
