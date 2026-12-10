# Sweep #25224 — Efficient Algorithms for Minrank and Index Coding for Low-Treewidth Graphs (`arXiv:2612.09939`, Cycle #2768)

- **Date:** 2026-12-09
- **Paper:** *Efficient Algorithms for Minrank and Index Coding for Low-Treewidth Graphs*, `arXiv:2612.09939` (`Complexity & Index Coding, Low-Treewidth Minrank Enumerators (cs.DS, cs.CC)`)
- **Contribution:** [#22788 — `contributions/2026-12-09_minrank_index_coding_low_treewidth/NOTE.md`](../contributions/2026-12-09_minrank_index_coding_low_treewidth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25129` | **Verifier SHA-256:** `7da16983b0b1a67756997694d012e53c739274bad63c4953888e9f3a6e4b5eae`
- **Verification:** **CLEAN PASS** — `python -W error verify_minrank_index_coding.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinrankIndexCodingTreewidth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-F_2 suites covering all 16 union matrices (Z^2={2:1,3:6,4:9}), exact 6x6 Schur rank formula (5), and C_5 index coding bounds (2,3,5)
- Formalized 20 Init-only Lean 4.36.0 theorems including enumPoly2_mul_identity, sepRankFormula_no_null_space, and indexSandwich_trans (ALL_ZERO_BAD)
