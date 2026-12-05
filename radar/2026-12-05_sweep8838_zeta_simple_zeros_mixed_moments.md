# Sweep #8838 — Simple Zeros of the Riemann Zeta-Function via Local Multiplicity & Mixed Moments (`arXiv:2611.34546`, Cycle #610)

- **Date:** 2026-12-05
- **Paper:** *Simple zeros of the Riemann zeta-function: a local multiplicity test and long mixed moments*, `arXiv:2611.34546` (`Analytic Number Theory, Riemann Zeta Zeros & Mollifier Mixed Moments`)
- **Contribution:** [#8531 — `contributions/2026-12-05_zeta_simple_zeros_mixed_moments/NOTE.md`](../contributions/2026-12-05_zeta_simple_zeros_mixed_moments/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8868` | **Lemma ID:** `LEM-2026-12-05-333315969`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 59 exact rational polynomial-integral & Schur-complement checks PASS (`FEJER_SCHUR_SKETCH`, `MULTIPLICITY_WITNESS_CHECKS`, record progression checks); Lean 4.36.0 `ZetaSimpleZerosMixedMoments.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `6d6115c229a00834222a6ef3e877a95777d0d1748b5118f04c372ab1709eec02`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Record Conditional Simple & Distinct Zero Bounds (`thm:main`, `thm:distinct`):** Under RH, simple zeros exceed **$71.27406684\%$** (breaking the $19/27 \approx 70.37\%$ Bui–Heath-Brown bound) and distinct zeros reach **$85.36823046\%$**, with explicit dual certificates across 2nd-order (`0.7073645768`) and 4th-order (`0.7094399755`) regimes.
**Pointwise Multiplicity Test & $T^{1/2}$ Barrier Bypass (`eq:intro-local`, `sec:intro-mixed`):** Nonnegative Fejér-type kernels enforce $m_\rho \le k(0) - 2\operatorname{Re} J(\rho) + o(1)$ at non-simple zeros while Gonek's lemma places long primes $p\le T^\psi$ in numerators against short moduli $h\le T^\theta$.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 59 exact rational checks verifying exact mixed covariance $C = 203/1920$, Schur variance $D_J = 115519/8755200$, and optimal weight $t^* = 141360/392159 \implies 276640/392159 > 19/27$.
