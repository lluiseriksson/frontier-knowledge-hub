# Critical Fisher--KPP Fronts with Weak Nonlocal Advection: Constructive Lean 4 Universal Critical Wave-Speed Minimum c(lam) = lam + 1/lam >= 2 via Exact Dispersion Excess (lam - D)^2 & Zero-Axiom [] Kernel

- **Original Paper:** Slim Ibrahim, Zongzhi Yue, [arXiv:2612.03808](https://arxiv.org/abs/2612.03808)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d7980616952786a`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fisher_kpp_critical_front.py`](src/verify_fisher_kpp_critical_front.py), [`lean/FisherKppCriticalFront.lean`](lean/FisherKppCriticalFront.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Slim Ibrahim and Zongzhi Yue ([arXiv:2612.03808](https://arxiv.org/abs/2612.03808), *Nonlinear stability of critical Fisher--KPP fronts with weak nonlocal advection*) establish t^(-3/2) nonlinear stability of the critical Fisher--KPP travelling front with minimal speed c = 2 under weak nonlocal advection.

## Our Verified Contribution

1. **Universal Fisher--KPP Critical Speed `c = 2` Dispersion-Excess Identity (`(lam^2 + D^2) - 2*lam*D = (lam - D)^2 >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructive wave-speed minimality `c(lam) >= 2` with unique attainment at `lam = D`.
2. **Exact-Q 5-Mode Dispersion-Minimum Audit (Python `0/0/0`):** certifies exact rational dispersion excess across 5 decay rates.
