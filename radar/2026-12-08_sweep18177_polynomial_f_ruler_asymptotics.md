# Sweep #18177 — Polynomial f-Ruler Asymptotics (`arXiv:2612.08564`, Cycle #1505)

- **Date:** 2026-12-08
- **Paper:** *Asymptotics for polynomial generalizations of Golomb rulers*, `arXiv:2612.08564` (`Additive Combinatorics / Sidon Sets (math.CO, math.NT)`)
- **Contribution:** [#17005 — `contributions/2026-12-08_polynomial_f_ruler_asymptotics/NOTE.md`](../contributions/2026-12-08_polynomial_f_ruler_asymptotics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18207` | **Lemma ID:** `LEM-2026-12-08-333316864`
- **Verification:** **CLEAN PASS** — python -W error verify_polynomial_f_ruler_asymptotics.py -> CHECKS=162/162, OVERALL: ALL PASS; lean -DwarningAsError=true PolynomialFRulerAsymptotics.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `aec9a4322769ec56abca951ba5c045dec9fa233eaabb6a0a4ce769511b833f6c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact polynomial summation lower bounds for f-rulers and LM-ruler sharp asymptotic constant c_LM^2 = 8/9
Exact triple-gap telescoping weight (r - h - 1)^a and strict positivity of single-gap weights r^a - 2(r-h)^a > 0 across r < 2h, a >= 1
Multiset G weight vs expected gap count combination (1+(2^{a+1}-3) = 2^{a+1}-2 vs 2^{a+1}) and small-a threshold bracket
