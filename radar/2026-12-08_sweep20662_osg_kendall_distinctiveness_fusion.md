# Sweep #20662 — OSG: Training-Free Objectness, Semantics, and Geometry Fusion for Zero-Shot Referring Expression Comprehension (`arXiv:2612.11259`, Cycle #2210)

- **Date:** 2026-12-08
- **Paper:** *OSG: Training-Free Objectness, Semantics, and Geometry Fusion for Zero-Shot Referring Expression Comprehension*, `arXiv:2612.11259` (`Zero-Shot Referring Expression Fusion & Rank Concordance (cs.CV, cs.AI)`)
- **Contribution:** [#18876 — `contributions/2026-12-08_osg_kendall_distinctiveness_fusion/NOTE.md`](../contributions/2026-12-08_osg_kendall_distinctiveness_fusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20692` | **Verifier SHA-256:** `53b0194f28c66fc4e43a83315323690f4ea54a1b597b0b042b1d1c6bd639f4e3`
- **Verification:** **CLEAN PASS** — `python -W error verify_osg_kendall_distinctiveness_fusion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OsgKendallDistinctivenessFusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-cue referring box tables confirming distinctiveness >= 0 and normalized Kendall tau independence in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including distinct3_nonneg, distinct3_shift, and pairCount_pos (ALL_ZERO_BAD)
