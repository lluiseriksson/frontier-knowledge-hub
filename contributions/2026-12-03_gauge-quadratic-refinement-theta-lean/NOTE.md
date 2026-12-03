# 4D SU(N)/Z_N Gauge Theory Discrete Theta Angles & Quadratic Refinements: Constructive Lean 4 Universal Quadratic Polarization, Even-N Pontryagin Square mod 2N Well-Definedness & Zero-Axiom [] SU(2)/SU(4)/Arf Kernel

- **Original Paper:** Louis Hugo Brewis, [arXiv:2612.02707](https://arxiv.org/abs/2612.02707)
- **Date (UTC):** 2026-12-03T11:43:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`51301d0d302cc842`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gauge_quadratic_refinement_theta.py`](src/verify_gauge_quadratic_refinement_theta.py), [`lean/GaugeQuadraticRefinementTheta.lean`](lean/GaugeQuadraticRefinementTheta.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Louis Hugo Brewis ([arXiv:2612.02707](https://arxiv.org/abs/2612.02707), *Torsion, quadratic refinements and covers in four-dimensional gauge theory I: The topological sector at every discrete theta angle*) analyzes 4D `SU(N)/Z_N` gauge-theory topological sectors, Pontryagin-square quadratic refinements, and discrete theta angles `p in Z_{2N}`.

## Our Verified Contribution

1. **Universal Quadratic-Refinement Bilinear Polarization `q(x+y) - q(x) - q(y) = 2*a*x*y`, Universal Even-`N = 2m` Pontryagin-Square Shift Invariance `(x + N*k)^2 - x^2 = 2N*(x*k + m*k^2)` (explaining why discrete theta angles live in `Z_{2N}` for even `N`) & Zero-Axiom `[]` `SU(2)/Z_2`, `SU(4)/Z_4`, `SU(6)/Z_6` + `Z_2 x Z_2` Arf `(3,1)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Pontryagin-square well-definedness mod `2N`.
2. **Even-`N` vs Odd-`N` Mod-`2N` Flux-Shift Audit, `Z_2 x Z_2` Quadratic-Refinement Arf Count & `SU(2)/Z_2` Discrete-Theta Partition Norms (Python `0/0/0`):** certifies exact rational Gauss-sum norms `{1, 1/2, 0, 1/2}`.
