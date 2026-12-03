# Choi-van Garrel-Katz-Takahashi Conjecture on Del Pezzo Surfaces: Constructive Lean 4 Universal Adjunction Degree Law, P^2 Formula & Zero-Axiom [] Cubic [9]_q Kernel

- **Original Paper:** Lutian Zhao, [arXiv:2612.04048](https://arxiv.org/abs/2612.04048)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`75db67d31afdf81d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cvgkt_del_pezzo_poincare.py`](src/verify_cvgkt_del_pezzo_poincare.py), [`lean/CVGKTDelPezzoPoincare.lean`](lean/CVGKTDelPezzoPoincare.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lutian Zhao ([arXiv:2612.04048](https://arxiv.org/abs/2612.04048), *Two proofs of the Choi-van Garrel-Katz-Takahashi conjecture*) gives two sheaf-theoretic proofs that the Poincare polynomial of `M_{beta,1}` on a del Pezzo surface `S` is divisible by `[w]_q = 1 + q + ... + q^{w-1}` (`w = (-K_S).beta`) with palindromic nonnegative quotient of degree `2*p_a(beta)`.

## Our Verified Contribution

1. **Universal Del Pezzo Adjunction Moduli-Degree Law `beta^2 + 1 = (w - 1) + 2*p_a(beta)`, Universal `P^2` Specialization & Zero-Axiom `[]` Cubic `[9]_q*(1+q+q^2)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that the quotient degree `2*p_a(beta)` matches `dim M_{beta,1} - (w - 1)` for all del Pezzo surfaces and all `P^2` degrees `d`, and kernel-certifies palindromicity and `chi(M_{3H,1}) = 27`.
2. **Exact Polynomial Division `P(M, q) / [w]_q` & Palindromicity/Nonnegativity Audit (Python `0/0/0`):** verifies exact quotient recovery for `P^2` (`d=1..4`) and `P^1 x P^1` (`(1,1)`).
