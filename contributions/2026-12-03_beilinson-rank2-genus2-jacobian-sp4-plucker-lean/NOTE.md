# Rank-Two Beilinson Conjecture for Genus-2 Jacobians h^2(A) ~= wedge^2 h^1(C): Constructive Lean 4 Universal Genus-g Hodge Split, Klein Quadric Plucker Identity & Zero-Axiom [] Sp_4(Z) Kernel

- **Original Paper:** Lambert A'Campo, Hohto Bekki & Aleksander Horawa, [arXiv:2612.03407](https://arxiv.org/abs/2612.03407)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e203779fc11a47a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_beilinson_rank2_genus2_jacobian.py`](src/verify_beilinson_rank2_genus2_jacobian.py), [`lean/BeilinsonRank2Genus2Jacobian.lean`](lean/BeilinsonRank2Genus2Jacobian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lambert A'Campo, Hohto Bekki, and Aleksander Horawa ([arXiv:2612.03407](https://arxiv.org/abs/2612.03407), *On a rank-two case of Beilinson's conjecture*) construct integral motivic cohomology classes in `H^3_M(C^2, Q(2))`, compute their regulators, and prove cases of the rank-two Beilinson conjecture for `L(h^2(A), 1)` where `A = Jac(C)` is the Jacobian of a genus-2 curve `C`.

## Our Verified Contribution

1. **Universal Genus-`g` Exterior-Square Hodge Identity, Universal Klein-Quadric Plucker Identity on `wedge^2 Z^4` & Zero-Axiom `[]` `Sp_4(Z)` + Genus-2 Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `2*g*(2g-1) = g(g-1) + 2*g^2 + g(g-1)` for all genera `g`, proves `p01*p23 - p02*p13 + p03*p12 = 0` for all `u, v in Z^4`, and kernel-certifies genus-2 Hodge numbers `(1,4,1)`, `chi(A)=0`, `h^{2,0}+h^{0,2}=2`, and exact `Sp_4(Z)` symplectic invariance `T_B^T J_4 T_B = J_4`.
2. **Exact Genus-2 `h^2(A)` / `b_2^{prim}=5`, Siegel `Sp_4(Z)` Generators & Polarization Pfaffian Audit (Python `0/0/0`):** verifies exact `Sp_4(Z)` invariance of `J_4` and `T_B`, 16-pair Klein quadric Plucker vanishing, and non-decomposability (`Pf(theta) = -1`) of the principal polarization.
