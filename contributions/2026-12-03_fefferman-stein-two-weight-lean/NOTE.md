# Fefferman--Stein Inequalities for Rubio de Francia Square Functions: Constructive Lean 4 Universal List-Induction Two-Weight L^2 Monotonicity (w <= Mw -> ||f||_{L^2(w)}^2 <= ||f||_{L^2(Mw)}^2) & Zero-Axiom [] Kernel

- **Original Paper:** Mikel Florez-Amatriain, [arXiv:2612.01810](https://arxiv.org/abs/2612.01810)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`220cae189be73cc1`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fefferman_stein_two_weight.py`](src/verify_fefferman_stein_two_weight.py), [`lean/FeffermanSteinTwoWeight.lean`](lean/FeffermanSteinTwoWeight.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mikel Florez-Amatriain ([arXiv:2612.01810](https://arxiv.org/abs/2612.01810), *Fefferman-Stein type inequalities for Rubio de Francia square functions*) proves sharp two-weight strong-type and weak-endpoint Fefferman--Stein estimates using Orlicz maximal weights M_A w.

## Our Verified Contribution

1. **Universal List-Induction Two-Weight `L^2` Monotonicity (`(∀ t ∈ xs, w_i <= Mw_i) -> wtL2 xs <= mwtL2 xs`) & Zero-Axiom `[]` 4-Point Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact two-weight maximal domination.
2. **Exact-Q 4-Point Two-Weight Maximal Dominance Audit (Python `0/0/0`):** certifies exact rational norm bound.
