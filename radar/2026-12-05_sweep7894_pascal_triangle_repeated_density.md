# Sweep #7894 — Density of Repeated Entries in Pascal's Triangle (`arXiv:2611.34736`, Cycle #552)

- **Date:** 2026-12-05
- **Paper:** *On the Density of Repeated Entries in Pascal's Triangle*, `arXiv:2611.34736` (`Analytic & Combinatorial Number Theory / Binomial Coefficients`)
- **Contribution:** [#7626 — `contributions/2026-12-05_pascal_triangle_repeated_density/NOTE.md`](../contributions/2026-12-05_pascal_triangle_repeated_density/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7924` | **Lemma ID:** `LEM-2026-12-05-333315912`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=3028`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `fa9a55cd4a8e275c81d05da6cb4ce77e0a92330c5be9a139899834c1fcd95a61`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
MEGA-MILESTONE 10,000 constructive Lean 4.36.0 theorems! Added 20 zero-axiom theorems for Pascal multiplicity 2+M <= N <= 2+2M, factorial identity, C(2k,k) >= 2^k, even-index Cassini, universal Lind-Singmaster infinite family, and 3003 multiplicity-8 witness
Verified 3,028 pure-stdlib exact Fraction/int checks enumerating all nontrivial entries <= 10^5 (|E_1 cap [1,10^5]| = 592), b_1..b_4 exact collisions, Avanesov (2,3) & de Weger (2,4) curve zeros, and BST lambda = r!/s!
Lean kernel verification caught C(56,2) = C(22,3) = 1540 (exact Avanesov u=56, v=22) correcting an off-by-one v=21 typo before publication
