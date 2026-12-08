# Sweep #19983 — Field-Induced Neel Vector Rotation and Magnon Gap in the Frustrated Antiferromagnet GdIn3 (`arXiv:2612.11246`, Cycle #1976)

- **Date:** 2026-12-08
- **Paper:** *Field-Induced Neel Vector Rotation and Magnon Gap in the Frustrated Antiferromagnet GdIn3*, `arXiv:2612.11246` (`Strongly Correlated Electrons & Frustrated Magnetism (cond-mat.str-el)`)
- **Contribution:** [#18487 — `contributions/2026-12-08_frustrated_antiferromagnet_magnon_gap/NOTE.md`](../contributions/2026-12-08_frustrated_antiferromagnet_magnon_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20013` | **Verifier SHA-256:** `dc1748f93003840fa0c4a1cb9ed88b5f0f4c1cc72bf8371d5d172588435b27fb`
- **Verification:** **CLEAN PASS** — `python -W error verify_frustrated_antiferromagnet_magnon_gap.py` -> `CHECKS=49`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FrustratedAntiferromagnetMagnonGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 49 exact-Q Gd^{3+} spin-7/2 Casimir factors (2S(S+1)/3 = 21/2), frustration instability thresholds, and Zeeman parity splits
- Formalized 20 Init-only Lean 4.36.0 theorems including neelExchangeSum_zero_frustrated, anisoZeeman_time_reversal_sum, and anisoZeeman_field_ordering (ALL_ZERO_BAD)
