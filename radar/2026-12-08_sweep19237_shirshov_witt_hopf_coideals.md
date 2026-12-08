# Sweep #19237 — Freeness of One-Sided Coideal Subalgebras & Cofreeness of Dual Hopf Quotients (`arXiv:2612.08758`, Cycle #1675)

- **Date:** 2026-12-08
- **Paper:** *A generalization of the Shirshov-Witt theorem*, `arXiv:2612.08758` (`Hopf Algebras, Noncommutative Algebra & Combinatorics (math.QA, math.RA)`)
- **Contribution:** [#17846 — `contributions/2026-12-08_shirshov_witt_hopf_coideals/NOTE.md`](../contributions/2026-12-08_shirshov_witt_hopf_coideals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19267` | **Lemma ID:** `LEM-2026-12-08-333317034`
- **Verification:** **CLEAN PASS** — python -W error verify_shirshov_witt_hopf_coideals.py -> CHECKS=158/158, OVERALL: ALL PASS; lean -DwarningAsError=true ShirshovWittHopfCoideals.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `69b0f50248e43dba45fb0895e01bf6dbe3b9b2049220ea65aed9afd36ae81f41`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Fraction Hilbert series verification of Cohn's weak algorithm H_R(t)=(1-H_{Q(R)}(t))^{-1} (NSym dim=2^{n-1}, multi-degree weak bases) alongside non-weak filtration counterexample F_n(k[x])=span{1,...,x^{2n}}
Exhaustive Chen-Fox-Lyndon word factorization and Witt necklace formula M_k(n) over binary/ternary words plus shuffle/deconcatenation and coshuffle Hopf bialgebra checks
Exact multibrace coproduct block-composition combinatorics and directed finite-dimensional coalgebra approximation W(U)_n for Theorem B cofreeness alongside 20 Lean 4.36.0 theorems
