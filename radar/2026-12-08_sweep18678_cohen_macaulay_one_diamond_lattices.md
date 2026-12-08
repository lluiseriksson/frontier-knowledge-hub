# Sweep #18678 — Cohen-Macaulay Join-Meet Ideals of One-Diamond Modular Lattices (`arXiv:2612.09798`, Cycle #1561)

- **Date:** 2026-12-08
- **Paper:** *Cohen--Macaulay join-meet ideals of modular lattices with one diamond*, `arXiv:2612.09798` (`Commutative Algebra & Algebraic Combinatorics / Cohen-Macaulay Lattices (math.AC, math.CO)`)
- **Contribution:** [#17411 — `contributions/2026-12-08_cohen_macaulay_one_diamond_lattices/NOTE.md`](../contributions/2026-12-08_cohen_macaulay_one_diamond_lattices/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18708` | **Lemma ID:** `LEM-2026-12-08-333316920`
- **Verification:** **CLEAN PASS** — python -W error verify_cohen_macaulay_one_diamond_lattices.py -> CHECKS=2664/2664, OVERALL: ALL PASS; lean -DwarningAsError=true CohenMacaulayOneDiamondLattices.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a924288c5ff89613585f605a674a05df8a014df29ffb688b2d1d073679ff0fb0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Hasse-diagram modular lattice & closed distributive sublattice enumeration confirming rk D = r - 1 (Theorem A) on Example 1 L_11 and failure on C_2 x C_3 + z (Theorem C)
Exact integer power-series verification of Theorem B Hilbert factor (1 + st + st^2 + t^3)*Hilb_P(t)*Hilb_Q(t) matching Corollary 6.4 complete-intersection (1+t)^4/(1-t)^5
Exact minimal prime height unmixedness verification ht P_D = n - 1 - rk D = n - r across diamond rank bounds and colon exact filtration depth transfer
