# Fixed Splits for Banach-Valued Chaoses: Constructive Lean 4 Universal 3-Variable Rademacher Degree-2 Chaos Zero-Mean & Exact Second-Moment Identity, Fixed-Split Decoupling Bound & Zero-Axiom [] Walsh Orthogonality Kernel

- **Original Paper:** Guangqian Zhao, [arXiv:2612.04243](https://arxiv.org/abs/2612.04243)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fee0315aed3fd94b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rademacher_chaos_decoupling.py`](src/verify_rademacher_chaos_decoupling.py), [`lean/RademacherChaosDecoupling.lean`](lean/RademacherChaosDecoupling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guangqian Zhao ([arXiv:2612.04243](https://arxiv.org/abs/2612.04243), *Fixed Splits for Banach-Valued Chaoses*) couples signed scalar tests on fixed input splits to control norms of Banach-valued multilinear chaoses.

## Our Verified Contribution

1. **Universal 3-Variable Degree-2 Rademacher Chaos Exact Zero-Mean & Second-Moment Identity `sum C(e)^2 = 8*(a^2 + b^2 + c^2)` Over All `{-1,+1}^3`, Universal Fixed-Split Decoupled Variance Bound `a^2 + b^2 <= a^2 + b^2 + c^2` & Zero-Axiom `[]` Walsh-Rademacher Orthogonality Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact chaos orthogonality and fixed-split decoupling.
2. **4-Variable Coupled Degree-2 Chaos (`16` Signs) & Fixed-Split `{0,1} x {2,3}` Decoupled Variance Audit (Python `0/0/0`):** certifies exact rational first and second moments.
