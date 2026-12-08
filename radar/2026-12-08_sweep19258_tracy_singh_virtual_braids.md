# Sweep #19258 — Tracy-Singh Virtual Cabling Homomorphisms, Primitiveness & H_{1,4} Odd Writhe (`arXiv:2612.11152`, Cycle #1696)

- **Date:** 2026-12-08
- **Paper:** *The Yang--Baxter Equation: Cabling, Tracy--Singh Products and Virtual Braid Representations*, `arXiv:2612.11152` (`Quantum Algebra, Knot Theory & Quantum Computing (math.QA, math.GT)`)
- **Contribution:** [#17867 — `contributions/2026-12-08_tracy_singh_virtual_braids/NOTE.md`](../contributions/2026-12-08_tracy_singh_virtual_braids/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19288` | **Lemma ID:** `LEM-2026-12-08-333317055`
- **Verification:** **CLEAN PASS** — python -W error verify_tracy_singh_virtual_braids.py -> CHECKS=32/32, OVERALL: ALL PASS; lean -DwarningAsError=true TracySinghVirtualBraids.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `c9491fda6c943680cbbe74770d3c34d853a73542cce8b7efb8d3cdccf5e0241a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Fraction verification of Proposition 2.6 canonical Tracy-Singh conjugation (I_2 x K_{22} x I_2)(A x B)(I_2 x K_{22} x I_2) and Theorem 4.5 primitive cabling c^{(2)} = Q((G^2)^{otimes 2} otimes (F^2)^{otimes 2})
Exact verification of YBE, VB_3 mixed relations, partial-trace enhancement & virtual exchange moves for H_{1,4}(p,q,k), distinguishing virtual trefoil 2k^2/(pq) from mirror 2pq/k^2 and squared TS invariant
Formalized Tracy-Singh canonical dimension associativity, S_3 flip braid relations, writhe negation cancellation, and cabling crossing counts across 20 Lean 4.36.0 theorems
