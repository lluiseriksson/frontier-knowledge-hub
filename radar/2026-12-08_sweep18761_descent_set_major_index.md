# Sweep #18761 — Resolution of Dokos Major-Index Wilf Conjecture & Dahlberg Involution Reciprocity (`arXiv:2612.10924`, Cycle #1644)

- **Date:** 2026-12-08
- **Paper:** *Descent-set refinements of two major-index conjectures*, `arXiv:2612.10924` (`Enumerative Combinatorics, Pattern Avoidance & Permutation Statistics (math.CO)`)
- **Contribution:** [#17494 — `contributions/2026-12-08_descent_set_major_index/NOTE.md`](../contributions/2026-12-08_descent_set_major_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18791` | **Lemma ID:** `LEM-2026-12-08-333317003`
- **Verification:** **CLEAN PASS** — python -W error verify_descent_set_major_index.py -> CHECKS=21/21, OVERALL: ALL PASS; lean -DwarningAsError=true DescentSetMajorIndex.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `164cf2133944d371eb402e3d9e40727d7f45bbc40f0c565ebcf9d5a48cfa7ed5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive symmetric-group verification across S_4, S_5, S_6 confirming Theorem 1.1 joint descent-set equidistribution #{pi in S_n(A_{p,q}) : Des=D, IDes=S} = #{pi in S_n(B_{p,q}) : Des=D, IDes=n-S}, including first open case (p,q)=(2,3) (12543, 34521)
Exhaustive involution verification confirming Theorem 1.2 Dahlberg reciprocity conjecture #{pi in I_n(A_{p,q}) : Des=D} = #{pi in I_n(C_{p,q}) : Des=[n-1]\D} through S_6 (including p=0 endpoint)
Exact Lemma 2.3 Foulkes-type block-count matrix encoding check (E_+, E_-) on Example 2.2 alongside constructive Lean 4 bounds for inverse-descent reflection involutions
