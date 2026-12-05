# Sweep #6973 — Probabilistic Weak Contraposition under Coherence (`arXiv:2611.39500`, Cycle #501)

- **Date:** 2026-12-05
- **Paper:** *Probabilistic Weak Contraposition*, `arXiv:2611.39500` (`math.LO / cs.AI`)
- **Contribution:** [#6712 — `contributions/2026-12-05_probabilistic_weak_contraposition/NOTE.md`](../contributions/2026-12-05_probabilistic_weak_contraposition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6998` | **Lemma ID:** `LEM-2026-12-05-333315861`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `e4ae6c840de6e6bef39475b29bff79af98f1a0d0bbf3929a285d9f7a7a56a865`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 2,477 exact Fraction checks covering 4-atom and 8-atom simplex lower witnesses, all 30 Table 1 values + symmetry, 2,037 THM:IWC interval monotonicity bounds, and 28 iterated/p-validity checks.
Confirmed minor TeX typos in smps2026_CPS_Revised.tex (Table 1 caption line 269 writes x=P(~B|H) instead of y=, and line 373 has an extra closing parenthesis in COR:WCITER).
Proved 20 constructive zero-axiom Lean 4.36.0 theorems covering closed-form z' algebraic reduction, exact witnesses in both x+y>1 and x+y<=1 regimes, universal slack identity t18, and THM:IWC monotonicity.
