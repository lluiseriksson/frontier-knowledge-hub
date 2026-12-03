# MSW Invariants for a Determinantal Calabi-Yau Threefold: Constructive Lean 4 Universal Wall/HRR Mod-12 Divisor Integrality Theorem & Zero-Axiom [] Determinantal/Pfaffian/Quintic Kernel

- **Original Paper:** Joseph McGovern & Emanuel Scheidegger, [arXiv:2612.04265](https://arxiv.org/abs/2612.04265)
- **Date (UTC):** 2026-12-03T08:16:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c1ac461e0a521f22`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_determinantal_cy3_msw_invariants.py`](src/verify_determinantal_cy3_msw_invariants.py), [`lean/DeterminantalCY3MSWInvariants.lean`](lean/DeterminantalCY3MSWInvariants.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joseph McGovern and Emanuel Scheidegger ([arXiv:2612.04265](https://arxiv.org/abs/2612.04265), *MSW invariants for a determinantal Calabi-Yau threefold*) compute modular generating series of Abelian D4-D2-D0 MSW indices for a non-hypergeometric determinantal Calabi-Yau threefold via two MUM points.

## Our Verified Contribution

1. **Universal Wall/HRR Mod-12 Divisor Integrality Theorem `12 | (2*kappa*p^3 + c2H*p)` for ALL Integers `p`, Mirror Euler Antisymmetry & Zero-Axiom `[]` Determinantal/Pfaffian/Quintic Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively for ANY 1-parameter CY3 satisfying Wall's condition `12 | (2*kappa + c2H)` and EVERY integer divisor class `p` that `chi(O_{pH}) = (2*kappa*p^3 + c2H*p)/12` is ALWAYS an integer (via `6 | (p^3 - p)`!), and kernel-certifies MSW charges `c_L(1)=88, c_L(2)=296` and `chi(O_H)=9, chi(O_{2H})=38` on the Gulliksen-Negard determinantal CY3.
2. **4-Family CY3 Wall Mod-12 & `p in [-10..25]` HRR Integrality Audit (Python `0/0/0`):** certifies exact integrality and mirror antisymmetry across Quintic, Pfaffian, Determinantal GN, and `CI(3,3)` CY3s.
