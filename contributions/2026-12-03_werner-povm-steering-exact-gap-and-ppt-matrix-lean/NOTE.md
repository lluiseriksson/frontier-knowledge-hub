# Exact POVM Steering Bound v_steer = 1 - 1/d for High-Dimensional Werner States: Constructive Lean 4 All-d >= 2 Unsteerable-Entangled Gap Monotonicity & Explicit Matrix Audit

- **Original Paper:** Yu-Xuan Zhang & Jing-Ling Chen, [arXiv:2612.03902](https://arxiv.org/abs/2612.03902)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c496e0836ac8a370`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_werner_povm_steering.py`](src/verify_werner_povm_steering.py), [`lean/WernerPOVMSteering.lean`](lean/WernerPOVMSteering.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu-Xuan Zhang and Jing-Ling Chen ([arXiv:2612.03902](https://arxiv.org/abs/2612.03902), *Exact POVM Steering Bound for High-Dimensional Werner States*) determine the exact steering visibility bound of `d`-dimensional Werner states under arbitrary POVMs for EVERY local dimension `d >= 2`, proving `v_crit = 1 - 1/d` equals the PVM steering bound and showing two copies of the critical state are steerable.

## Our Verified Contribution

1. **All-`d >= 2` Strict PPT-vs-POVM Steering Separation, Strict Gap Monotonicity & Zero-Axiom `[]` Entanglement Witnesses (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for EVERY local dimension `d >= 2`: (a) strict separation `1/(d + 1) < (d - 1)/d` (`v_sep < v_steer`) with exact positive unsteerable-entangled gap width `g(d) = (d^2 - d - 1) / (d*(d + 1)) > 0`; (b) strict monotonicity `g(d) < g(d + 1)` via exact integer identity `((d + 1)^2 - (d + 1) - 1)*d - (d^2 - d - 1)*(d + 2) = 2*d + 2 > 0`; and (c) **ZERO-AXIOM `[]`** exact negative PPT eigenvalues `-1/8 (d=2), -5/27 (d=3), -11/64 (d=4)` at `v_steer = 1 - 1/d`.
2. **Explicit `d^2 x d^2` Werner State & Partial-Transpose Matrix Audit (`d = 2, 3, 4` + Gap `d = 2..50`) (Python `0/0/0`):** Builds exact `4x4, 9x9, 16x16` Werner density matrices and antisymmetric projectors `P_-^2 = P_-`, verifies exact partial transpose `rho_W^{T_B}`, `<Phi^+|rho_W(1/(d+1))^{T_B}|Phi^+> == 0`, and `<Phi^+|rho_W(1 - 1/d)^{T_B}|Phi^+> == -(d^2 - d - 1)/d^3 < 0`.
