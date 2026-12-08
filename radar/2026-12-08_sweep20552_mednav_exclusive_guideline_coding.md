# Sweep #20552 — MedNav: Navigating Guideline Graphs for Evidence-Grounded Surgical Procedure Coding (`arXiv:2612.11687`, Cycle #2100)

- **Date:** 2026-12-08
- **Paper:** *MedNav: Navigating Guideline Graphs for Evidence-Grounded Surgical Procedure Coding*, `arXiv:2612.11687` (`Clinical Decision Graphs & Minimax Coding (cs.CL, cs.AI)`)
- **Contribution:** [#18766 — `contributions/2026-12-08_mednav_exclusive_guideline_coding/NOTE.md`](../contributions/2026-12-08_mednav_exclusive_guideline_coding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20582` | **Verifier SHA-256:** `43de1c186a162d9930f7d683ec63132961ede3c70d64cbb7ed7d2a9c1fe0aa11`
- **Verification:** **CLEAN PASS** — `python -W error verify_mednav_exclusive_guideline_coding.py` -> `CHECKS=13`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MednavExclusiveGuidelineCoding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 13 exact integer partitions across reachable (|T_F|, |U_F|) pairs and greedy binary split shrinkage checks
- Formalized 20 Init-only Lean 4.36.0 theorems including medOut_le_three, medOut_code_implies_t_one, and maxSplit_balanced_half (ALL_ZERO_BAD)
