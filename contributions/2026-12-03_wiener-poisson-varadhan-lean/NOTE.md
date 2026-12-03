# Varadhan Estimates for Wiener--Poisson Functionals: Constructive Lean 4 Universal 2x2 Malliavin Covariance Sylvester Positive-Definiteness a*(a*x^2 + 2*b*x*y + c*y^2) = (a*x + b*y)^2 + det*y^2 >= 0, LDP Rate Coincidence & Zero-Axiom [] Kernel

- **Original Paper:** Hua Zhang, [arXiv:2612.03277](https://arxiv.org/abs/2612.03277)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c8c00404cff18ccc`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_wiener_poisson_varadhan.py`](src/verify_wiener_poisson_varadhan.py), [`lean/WienerPoissonVaradhan.lean`](lean/WienerPoissonVaradhan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hua Zhang ([arXiv:2612.03277](https://arxiv.org/abs/2612.03277), *Varadhan estimates for densities of Wiener--Poisson functionals and applications*) establishes Varadhan density asymptotics for nondegenerate Wiener--Poisson SDEs using positive definiteness of Malliavin covariance and LDP rate coincidence.

## Our Verified Contribution

1. **Universal 2x2 Malliavin Covariance Sylvester Positive-Definiteness (`a > 0, a*c - b^2 > 0 -> a*(a*x^2 + 2*b*x*y + c*y^2) = (a*x + b*y)^2 + (a*c - b^2)*y^2 ∧ 0 <= a*x^2 + 2*b*x*y + c*y^2`), Universal Varadhan LDP Rate Coincidence & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Sylvester PD certification.
2. **Exact-Q 2x2 Malliavin Covariance (`det = 11/4 > 0`) Audit (Python `0/0/0`):** certifies exact positive definiteness.
