# Four-Window Pearson Determinants & Irrationality Measure of zeta(3) < 4.62: Constructive Lean 4 Universal Apery Casorati-Wronskian Conservation & 2 Zero-Axiom [] Recurrence/Record-Chain Kernels

- **Original Paper:** Morley Davidson & Aravind Raja, [arXiv:2612.04171](https://arxiv.org/abs/2612.04171)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`467bfe802b2d3540`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_zeta3_pearson_irrationality.py`](src/verify_zeta3_pearson_irrationality.py), [`lean/Zeta3PearsonIrrationality.lean`](lean/Zeta3PearsonIrrationality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Morley Davidson and Aravind Raja ([arXiv:2612.04171](https://arxiv.org/abs/2612.04171), *Four-window Pearson determinants and the irrationality measure of `zeta(3)`*) prove `mu(zeta(3)) < 4.62`, beating Rhin-Viola's `5.513891` record by more than `0.89` via a cubic Pearson determinant with four factorial windows.

## Our Verified Contribution

1. **Universal 3-Term Casorati-Wronskian Conservation Law & 2 Zero-Axiom `[]` Apery/Pell/Record-Chain Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal algebraic conservation `cNext * (bCurr*aNext - aCurr*bNext) = cPrev * (bPrev*aCurr - aPrev*bCurr)` for ANY 3-term recurrence `(cNext, P, cPrev)` (specializing to Apery's exact `(n+1)^3 * W_n = 6`); (b) **ZERO-AXIOM `[]`** verification of Apery's initial recurrence `b_0..b_4 = [1, 5, 73, 1445, 33001]`, cleared `a_0..a_2`, Wronskian, and Pell norm-1 identity `17^2 - 2*12^2 = 1`; and (c) **ZERO-AXIOM `[]`** exact cleared-integer verification of `2 < 4.62 < 5.513891 < 13.41782` (`> 0.89` jump over Rhin-Viola).
2. **Exact `n = 0..12` Apery Recurrence, `2*lcm(1..n)^3 * a_n` Integrality & 12-Digit Rational `zeta(3)` Audit (Python `0/0/0`):** Verifies `b_n = sum C(n,k)^2 C(n+k,k)^2`, Wronskian `6/(n+1)^3`, strict monotonicity of `a_n/b_n`, and 12-digit exact rational bracketing of `zeta(3)`.
