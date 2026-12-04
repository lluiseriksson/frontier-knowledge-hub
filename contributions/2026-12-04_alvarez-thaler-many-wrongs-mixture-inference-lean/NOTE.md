# Many Wrongs Make a Right: Leveraging Biased Simulations Toward Unbiased Parameter Inference (doi:10.1103/lts9-9799 / arXiv:2604.02219): Constructive Lean 4.36.0 Convex-Mixture Bracket Theorem & Kernel

- **Original Source:** Ezequiel Alvarez, Sean Benevedes, Manuel Szewc, Jesse Thaler, [doi:10.1103/lts9-9799](https://doi.org/10.1103/lts9-9799)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ece1a11793cfdbf1`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_many_wrongs_mix.py`](src/verify_many_wrongs_mix.py), [`lean/ManyWrongsMix.lean`](lean/ManyWrongsMix.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Ezequiel Alvarez, Sean Benevedes, Manuel Szewc, and Jesse Thaler (*PRX Intelligence*, [doi:10.1103/lts9-9799](https://doi.org/10.1103/lts9-9799) / [arXiv:2604.02219](https://arxiv.org/abs/2604.02219)) propose a template-adapted mixture model that harnesses multiple biased simulations to achieve unbiased signal-fraction parameter inference despite simulation-data mismodeling.

## Our Verified Contribution

1. **Universal Convex-Mixture Bracket Theorem & Zero-Axiom Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `many_wrongs_mix` constructively without `Classical.choice` (`bRate <= sRate`, `alpha <= denom -> denom*bRate <= alpha*sRate + (denom - alpha)*bRate <= denom*sRate`) and certifies `(b=20, s=85, alpha=37, denom=100 => 2000 <= 4405 <= 8500)` with zero axioms.
2. **Exact Rational Mixture-Simplex Unbiasedness Audit (Python `0/0/0`):** checks exact `Fraction` convexity over biased simulation mixture weights.
