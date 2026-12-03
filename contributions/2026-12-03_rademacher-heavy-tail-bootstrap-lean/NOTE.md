# Heavy-Tailed High-Dimensional Rademacher Wild Bootstrap: Constructive Lean 4 Universal 4-Sign Rademacher Second-Moment Exactness, Universal Max-Statistic L_inf <= L_1/L_2 Domination & Zero-Axiom [] Bootstrap Kernel

- **Original Paper:** Jonathan B. Hill, [arXiv:2612.03987](https://arxiv.org/abs/2612.03987)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6d93024e9e72bff`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rademacher_heavy_tail_bootstrap.py`](src/verify_rademacher_heavy_tail_bootstrap.py), [`lean/RademacherHeavyTailBootstrap.lean`](lean/RademacherHeavyTailBootstrap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jonathan B. Hill ([arXiv:2612.03987](https://arxiv.org/abs/2612.03987), *Heterogeneous Frechet Approximations and Wild Bootstrap for Sums of High-Dimensional Physical Dependent Heavy Tailed Random Variables*) establishes Frechet approximations and a high-dimensional Rademacher-multiplier wild bootstrap for heavy-tailed max statistics.

## Our Verified Contribution

1. **Universal 4-Sign Rademacher Wild-Bootstrap Exact Zero-Mean & Second-Moment Invariance (`sum_{s in {-1,+1}^2} (s1*x1 + s2*x2)^2 = 4*(x1^2 + x2^2)`), Universal Max-Statistic `L_inf <= L_1` and `L_inf^2 <= L_2^2` Domination & Zero-Axiom `[]` Bootstrap Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact variance preservation and max-norm domination.
2. **8-Sign 3D Rademacher Wild-Bootstrap Exact Variance Match & Max-Statistic Norm Audit (Python `0/0/0`):** certifies exact rational heavy-tailed wild-bootstrap moments.
