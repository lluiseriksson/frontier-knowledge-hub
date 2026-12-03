# Stable Wildness of Free Metabelian Lie Algebras: 100% ZERO-AXIOM Lean 4 Proofs of Cubic Chein & Lie-Anick Invertibility + Stable-Wildness Obstruction & Shmel'kin Audit

- **Original Paper:** Alexei G. Miasnikov & Ivan P. Shestakov, [arXiv:2612.01590](https://arxiv.org/abs/2612.01590)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c5333538e11621a`), Lean 4.36.0 `3/3` (**100% ZERO-AXIOM `[]`**)
- **Files:** [`src/verify_metabelian_lie_wildness.py`](src/verify_metabelian_lie_wildness.py), [`lean/MetabelianLieWildness.lean`](lean/MetabelianLieWildness.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexei G. Miasnikov and Ivan P. Shestakov ([arXiv:2612.01590](https://arxiv.org/abs/2612.01590), *Stable wildness and tame quotients of free metabelian Lie algebras*) prove that the cubic Chein automorphism `chi(w) = w + [[t,z], w]` (`eq:cubic-chein`, Theorem `thm:chein`) and the 4-variable Lie-Anick automorphism `Phi = (x + [h, z], y + [t, h], z, t)` with `h = [t, x] - [y, z]` (`eq:lie-anick`, Theorem `thm:lie-anick`) are stably wild over every field via a `GL(V)`-equivariant invariant `omega : IAut(M_n) -> Lambda^2 V` vanishing on tame automorphisms `T_n` (`thm:quotient`).

## Our Verified Contribution

1. **100% ZERO-AXIOM (`3/3 []`) Constructive Formalization (Lean 4):** Over an abstract metabelian Lie algebra `MetabelianLie L`, proves with **ZERO axioms whatsoever (`[]`)**:
   - Exact invertibility of the cubic Chein automorphism (`chi_inv(w) = w - [[t,z], w]`),
   - Exact invariance `Phi(h) = h` (via Jacobi + metabelianity `[h, [t, z]] = 0`) and exact inverse `Phi^{-1}(x,y,z,t) = (x - [h,z], y - [t,h], z, t)` of the 4-variable Lie-Anick automorphism,
   - The general inductive stable-wildness obstruction theorem (`omega(phi) != 0 =>` non-tame after any `k` generator extensions).
2. **First-Principles Faithful Shmel'kin/Magnus `M_4` Audit (Python `0/0/0`):** Implements the exact faithful Shmel'kin embedding `M_4 -> Q[x]_1 ltimes Q[x]^4`, verifies Jacobi + metabelianity, confirms `chi o chi^{-1} = id`, `Phi(h) = h`, `Phi o Phi^{-1} = id` on generators & higher commutators, and computes the exact Fox/Magnus Jacobian perturbations (`-xt e_z + xz e_t` for `chi`; `diag(-zt, +zt, 0, 0)` with trace `0` for `Phi`).
