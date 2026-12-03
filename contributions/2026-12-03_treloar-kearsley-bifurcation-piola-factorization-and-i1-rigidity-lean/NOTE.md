# Avoiding the Treloar-Kearsley Bifurcation: Constructive Lean 4 Exact Mooney-Rivlin Piola-Stress Factorization, Pure I_1 Rigidity & Asymmetric c_2 > 0 Witness

- **Original Paper:** Jendrik Voss, Afshin Anssari-Benam & Robert J. Martin, [arXiv:2612.02309](https://arxiv.org/abs/2612.02309)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d23b1baebae504d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_treloar_kearsley_bifurcation.py`](src/verify_treloar_kearsley_bifurcation.py), [`lean/TreloarKearsleyElasticity.lean`](lean/TreloarKearsleyElasticity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jendrik Voss, Afshin Anssari-Benam, and Robert J. Martin ([arXiv:2612.02309](https://arxiv.org/abs/2612.02309), *Avoiding the Treloar-Kearsley bifurcation: a further constitutive condition in idealized isotropic incompressible nonlinear elasticity?*) analyze equibiaxial equal-load bifurcation of incompressible sheets (`λ_1 λ_2 λ_3 = 1`), where `I_1`-only strictly increasing energies forbid asymmetric equal-load states while `I_2`-dependent energies admit the Treloar–Kearsley bifurcation.

## Our Verified Contribution

1. **Exact Denominator-Free Mooney–Rivlin Piola-Stress Factorization & Pure `I_1` Rigidity (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively for ALL `l1, l2, c1, c2 : Int` that the scaled equibiaxial nominal force difference factors EXACTLY as `F_1 - F_2 = 2 (l_1 - l_2) [c_1 (l_1^3 l_2^3 + 1) + c_2 (l_1^2 + l_1 l_2 + l_2^2 - l_1^4 l_2^4)]`; deduces **strict Treloar–Kearsley exclusion for pure `I_1` energies** (`l_1, l_2, c_1 > 0, c_2 = 0 -> (F_1 = F_2 <-> l_1 = l_2)`) AND certifies the explicit `c_2 > 0` bifurcation sign-reversal witness `F_1(2, 1, 1, 2) < F_2(2, 1, 1, 2)`!
2. **341-Check Exact Rational Piola-Stress & `I_1` AM–GM Audit (Python `0/0/0`):** Audits `216` exact rational equibiaxial states (confirming `c_2 = 0` rigidity & `40` `c_2 > 0` sign reversals) plus `125` `I_1` AM–GM checks.
