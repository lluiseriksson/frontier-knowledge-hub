# Sweep #18777 — Explicit Ordered Formulas & Binary Lie Generation of Higher Antibrackets from Arity 4 (`arXiv:2612.09962`, Cycle #1660)

- **Date:** 2026-12-08
- **Paper:** *Two ordered formulas for higher antibrackets*, `arXiv:2612.09962` (`Homotopical Algebra, Batalin-Vilkovisky Algebras & Differential Operators (math.QA, math.RA)`)
- **Contribution:** [#17510 — `contributions/2026-12-08_higher_antibrackets_ordered_formulas/NOTE.md`](../contributions/2026-12-08_higher_antibrackets_ordered_formulas/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18807` | **Lemma ID:** `LEM-2026-12-08-333317019`
- **Verification:** **CLEAN PASS** — python -W error verify_higher_antibrackets_ordered_formulas.py -> CHECKS=108/108, OVERALL: ALL PASS; lean -DwarningAsError=true HigherAntibracketsOrderedFormulas.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `6a0d9feed8067221433cf7ea5799ca4435722fb217efef630048d04bf12fb556`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact U(g) Nijenhuis-Richardson word-rewriting verifying Phi^5_f PBW expansion (equ.caso5PBW) and polynomial model quotient annihilation (rho_2^2 + 1/15 rho_1^4 + 2/5 rho_1^2 rho_2 - 2 rho_4)(t) = 0
Exact Q[x,t] operator action D_k confirming both Theorem thm.main1, reversed Theorem thm.main2 (with vanishing terminal rho_n coefficient), and Manetti-Ricciardi Conj 2.4 across n=3..8
Constructive Lean 4.36.0 proofs of Koszul term counts, NR commutator scalars, binary-generation support drop, and denominator positivity
