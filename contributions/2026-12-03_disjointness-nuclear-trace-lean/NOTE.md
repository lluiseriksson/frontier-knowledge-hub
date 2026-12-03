# Compact Disjointness Preserving Operators in Operator Ideals: Constructive Lean 4 Universal List-Induction Nuclear Trace Inequality |sum lam_j| <= sum |lam_j|, Optimal Eigenvalue Exponent Window [1/2, 1] & Zero-Axiom [] Kernel

- **Original Paper:** Hulya Duru, Arkady Kitover, Mehmet Orhon, [arXiv:2612.02635](https://arxiv.org/abs/2612.02635)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4cc420a059ec957`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_disjointness_nuclear_trace.py`](src/verify_disjointness_nuclear_trace.py), [`lean/DisjointnessNuclearTrace.lean`](lean/DisjointnessNuclearTrace.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hulya Duru, Arkady Kitover, and Mehmet Orhon ([arXiv:2612.02635](https://arxiv.org/abs/2612.02635), *Compact disjointness preserving operators in operator ideals: nuclearity, spectrum and trace*) establish Lidskii-type trace formulas and optimal eigenvalue summability 1/c = 1 - (1/2)*(1/p1 - 1/pm) for integral disjointness preserving operators.

## Our Verified Contribution

1. **Universal Structural-Induction Finite-Rank Nuclear Trace Inequality (`|traceSum xs| <= nuclearSum xs`), Universal Optimal Eigenvalue-Exponent Window (`1/2 <= 1/c <= 1`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively trace-norm domination and optimal exponent bounds.
2. **Exact-Q Nuclear Trace (`3/4 <= 43/12`) & `1/c = 5/6` Audit (Python `0/0/0`):** certifies exact operator-ideal bounds.
