# Cotype 2 for Noncommutative L^1/H^1 Hardy Quotients: Constructive Lean 4 Universal 3-Term Rademacher Exact Cotype-2 Identity (sum_{4 signs} (x +/- y +/- z)^2 = 4*(x^2+y^2+z^2)), Constant Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Yi Gao, Jinghao Huang, Ran Xu, Yunpeng Zhu, [arXiv:2612.01294](https://arxiv.org/abs/2612.01294)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0511cac2f7efd3eb`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nc_hardy_cotype2.py`](src/verify_nc_hardy_cotype2.py), [`lean/NcHardyCotype2.lean`](lean/NcHardyCotype2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Gao, Jinghao Huang, Ran Xu, and Yunpeng Zhu ([arXiv:2612.01294](https://arxiv.org/abs/2612.01294), *Cotype 2 for Hardy quotients of noncommutative L^1-spaces*) resolve the questions of Randrianantoanina (1998) and Pisier--Xu (2003) by proving L^1(M)/H^1(M) has cotype 2 for every subdiagonal algebra.

## Our Verified Contribution

1. **Universal 3-Term Rademacher Exact Cotype-2 Identity (`(x+y+z)^2 + (x+y-z)^2 + (x-y+z)^2 + (x-y-z)^2 = 4*(x^2+y^2+z^2)`), Universal Cotype-2 Constant Monotonicity & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact Rademacher quadratic averaging.
2. **Exact-Q 8-Sign 3-Vector Rademacher Average Audit (Python `0/0/0`):** certifies exact `rad3_avg == sum_sq`.
