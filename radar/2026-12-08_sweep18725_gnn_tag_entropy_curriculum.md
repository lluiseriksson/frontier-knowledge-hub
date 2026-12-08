# Sweep #18725 — Structure-Agnostic Node-Tag Shannon Entropy & Lossless Mixed-Radix 9D Compression (`arXiv:2612.09741`, Cycle #1608)

- **Date:** 2026-12-08
- **Paper:** *Tag Entropy: A Structure-Agnostic Curriculum Learning Framework for Graph Neural Networks*, `arXiv:2612.09741` (`Graph Neural Networks, Curriculum Learning & Information Theory (cs.LG)`)
- **Contribution:** [#17458 — `contributions/2026-12-08_gnn_tag_entropy_curriculum/NOTE.md`](../contributions/2026-12-08_gnn_tag_entropy_curriculum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18755` | **Lemma ID:** `LEM-2026-12-08-333316967`
- **Verification:** **CLEAN PASS** — python -W error verify_gnn_tag_entropy_curriculum.py -> CHECKS=16/16, OVERALL: ALL PASS; lean -DwarningAsError=true GnnTagEntropyCurriculum.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `42f33962a0228df1b3ad9b8917c82fa05baf916398475d5d24f8984a6d2f7c99`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact dyadic Shannon tag entropy verification confirming H_norm == 1 for balanced K in {2,4,8}, H_norm = 7/8 < 1 for skewed [4,2,1,1], and exact invariance under edge rewiring
Exhaustive bijectivity verification across all 4,608 states of a 9D categorical molecular mixed-radix encoder/decoder mimicking OGBG-MOLHIV atom tuples
Exact root-pacing (C0 = 1/5, T = 200) and CurBench empirical lift checks (PROTEINS GIN 74.11% -> 77.86%, PROTEINS GAT 64.46% -> 72.32%, MUTAG GAT 69.47% -> 73.68%)
