# Sweep #4683 — Special Values, Higher Fitting Ideals & Birch–Tate for Tori (`arXiv:2612.06070`, Cycle #309)

- **Date:** 2026-12-04
- **Author & Paper:** Xuyang Chen (Fudan University), *Special values of zeta functions, higher Fitting ideals and the Birch--Tate formula for tori*, `arXiv:2612.06070` (`math.NT`)
- **Contribution:** [#4581 — `contributions/2026-12-04_special_values_higher_fitting_ideals/NOTE.md`](../contributions/2026-12-04_special_values_higher_fitting_ideals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4706` | **Lemma ID:** `LEM-2026-12-04-333315669`
- **Verification:** Clean pass audit — pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`0 ms`, SHA-256 `453cf896c0ab893ea398c1cd1a97d067dd4dead5a261bd8b0d3efcd2745b6f85`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Unconditional Birch–Tate & Rank-Zero Lichtenbaum Formulas (`T1`–`T6`):** Verified exact parity duality across $n \equiv 0, 2 \pmod 4$ (`Theorem 2.1`, `Corollary 2.4`), concrete $F=\Q$ weights ($n=2..12$ via exact Bernoulli numbers), periodic $C_2$ cohomology (`Proposition 2.6`), and rank-0 $2^d \ge 2$ spherical regulator discrepancy (`Proposition 3.1`).
2. **Coates–Sinnott Equality & Higher Fitting Ideals (`T7`–`T18`):** Certified `Theorem 4.1` parity factor $c_n(F)$, upper block-triangular `res_infty` minor scaling by exact $2^d$, `Lemma 4.2` determinant-Fitting cancellation, singleton prime generation (`Theorem 5.1`), Kolyvagin binomial valuation $v_p\binom{p^{2N}}{i} \ge 2N - v_p(i) \ge N$, characteristic-$3$ group-norm degree $3^{2N}-1 \in J^2$ (`Lemma 5.4`), and exact $p=3$ counterexamples (`-360, -60, -6, -3`) to Yin's Conjectures 3.1, 3.2, and 4.3 (`Theorems 5.5–5.6`).
3. **Yamazaki's Generalized Birch–Tate for Tori (`T19`–`T20`):** Verified the $d^2 \cdot d^2 = d^4$ norm-trivialization degree (`Theorem 6.4`), isogeny invariance (`Theorem 6.7`) via $\operatorname{Frob}_v - 1$ finite-module kernel/cokernel equality, and Artin induction closure.
