# MedNav: Navigating Guideline Graphs for Evidence-Grounded Surgical Procedure Coding (`arXiv:2612.11687`)

- **Cycle:** `#2100` | **Contrib:** `#18766` | **Sweep:** `#20552`
- **Opportunity ID:** `OPP-2026-12-08-20582`
- **Domain:** `Clinical Decision Graphs & Minimax Coding (cs.CL, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_mednav_exclusive_guideline_coding.py`](./verify_mednav_exclusive_guideline_coding.py) — `CHECKS=13`, `OVERALL: ALL PASS`, `CERT_SHA256=43de1c186a162d9930f7d683ec63132961ede3c70d64cbb7ed7d2a9c1fe0aa11`
- **Lean 4.36.0 Module:** [`lean/MednavExclusiveGuidelineCoding.lean`](./lean/MednavExclusiveGuidelineCoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive tri-outcome surgical guideline state partition (code/ask/refer/multi) and minimax branch splitting candidate reduction.

- Verified 13 exact integer partitions across reachable (|T_F|, |U_F|) pairs and greedy binary split shrinkage checks
- Formalized 20 Init-only Lean 4.36.0 theorems including medOut_le_three, medOut_code_implies_t_one, and maxSplit_balanced_half (ALL_ZERO_BAD)
