# Sweep #22148 — Beyond Class Balance: Concept-Aware Coreset Selection for Object Detection (`arXiv:2612.10905`, Cycle #2361)

- **Date:** 2026-12-09
- **Paper:** *Beyond Class Balance: Concept-Aware Coreset Selection for Object Detection*, `arXiv:2612.10905` (`Concept-Aware Object Detection Coresets & Spectral Participation Ratio (cs.CV, cs.LG)`)
- **Contribution:** [#20097 — `contributions/2026-12-09_coreset_npr_participation/NOTE.md`](../contributions/2026-12-09_coreset_npr_participation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22178` | **Verifier SHA-256:** `2b11dbd072ac025e9ef188075bd0202f211aa161cd51bbc27045987f6f08125a`
- **Verification:** **CLEAN PASS** — `python -W error verify_coreset_npr_participation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoresetNprParticipation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q NPR spectral upper bound <= 1, floor budget monotonicity, and unit-L2 feature normalization checks
- Formalized 20 Init-only Lean 4.36.0 theorems including npr2_id, nprNum2_le_den, and nprNum3_le_den (ALL_ZERO_BAD)
