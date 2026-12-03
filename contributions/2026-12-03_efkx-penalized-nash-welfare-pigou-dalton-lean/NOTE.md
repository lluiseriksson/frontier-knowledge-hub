# Improved EFkX with EF1 via Penalized Nash Welfare: Constructive Lean 4 Universal Pigou-Dalton Strict Nash-Welfare Improvement, AM-GM Bound & Zero-Axiom [] Utilitarian-vs-MNW Separation Kernel

- **Original Paper:** Georgios Amanatidis, Anna Korfiati, Spyridon Matiatos, Alexandros A. Voudouris, [arXiv:2612.02868](https://arxiv.org/abs/2612.02868)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40303849a18e31be`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_efkx_penalized_nash_welfare.py`](src/verify_efkx_penalized_nash_welfare.py), [`lean/EFkXPenalizedNashWelfare.lean`](lean/EFkXPenalizedNashWelfare.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Georgios Amanatidis, Anna Korfiati, Spyridon Matiatos, and Alexandros A. Voudouris ([arXiv:2612.02868](https://arxiv.org/abs/2612.02868), *The More You Get, the Less It Counts: Improved EFkX with EF1 via Penalized Nash Welfare*) improve EFkX+EF1 fair-division guarantees using penalized Nash social welfare.

## Our Verified Contribution

1. **Universal Pigou-Dalton Strict Nash-Welfare Improvement `(u1-t)(u2+t) - u1*u2 = t*(u1 - u2 - t) > 0`, Universal 2-Agent AM-GM Bound & Zero-Axiom `[]` Utilitarian-vs-MNW Separation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that transferring utility from richer to poorer strictly increases Nash welfare.
2. **Exhaustive 729-Allocation 3-Agent MNW -> EF1 Verification, Pigou-Dalton Grid & Utilitarian-vs-MNW Audit (Python `0/0/0`):** certifies exact EF1 fairness of the global MNW allocation.
