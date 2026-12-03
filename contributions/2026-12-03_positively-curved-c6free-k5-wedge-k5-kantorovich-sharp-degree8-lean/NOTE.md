# Positively Curved Graphs Without Even Cycles: Lean 4 Exact Kantorovich-Rubinstein Dual Curvature on K_5 . K_5 (kappa = +1/4, +5/4) & Zero-Axiom [] Sharpness of Delta <= 8

- **Original Paper:** Linyuan Lu, [arXiv:2612.03256](https://arxiv.org/abs/2612.03256)
- **Date (UTC):** 2026-12-03T05:43:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5d132b9b26f8f2e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_positively_curved_even_cycle_degree.py`](src/verify_positively_curved_even_cycle_degree.py), [`lean/PositivelyCurvedEvenCycleDegree.lean`](lean/PositivelyCurvedEvenCycleDegree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linyuan Lu ([arXiv:2612.03256](https://arxiv.org/abs/2612.03256), *Positively curved graphs without even cycles*) proves that every positively Lin-Lu-Yau curved `C_{2k}`-free graph has bounded maximum degree `Delta <= 161 k^2`, and establishes the sharp bound `Delta <= 8` for `C_6`-free positively curved graphs with minimum degree `delta >= 3`.

## Our Verified Contribution

1. **Exact Kantorovich-Rubinstein Dual Lin-Lu-Yau Curvature on `K_5 . K_5` (`+1/4` hub, `+5/4` non-hub) & Zero-Axiom `[]` Sharpness of `Delta <= 8` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Constructs the explicit 9-vertex extremal graph `K_5 . K_5` (two `K_5` cliques glued at a single hub vertex `v_0`) and proves constructively: (a) universal Kantorovich-Rubinstein dual bound `kappa(v_0, u) >= 1/4 > 0` across ALL 1-Lipschitz potentials `f` on every hub edge, with matching extremal witness attaining `kappa(v_0, u) = 1/4`; (b) exact `kappa(u_1, u_2) = 5/4 > 0` on every non-hub edge; and (c) **ZERO-AXIOM `[]`** kernel verification that `deg(v_0) = 8`, `delta = 4 >= 3`, and zero cross-edges exist between `{1..4}` and `{5..8}` (certifying `C_6`-freeness and exact sharpness of `Delta <= 8`!).
2. **Exact Primal-Dual Transport LP & All-Edge LLY Curvature Audit on `K_5 . K_5` & `K_r . K_r` Family (Python `0/0/0`):** Verifies exact primal transport plans and dual 1-Lipschitz potentials on all 20 edges of `K_5 . K_5` (confirming `kappa = +1/4` on 8 hub edges, `+5/4` on 12 non-hub edges) and shows `K_r . K_r` has `kappa_hub = 1 - (r - 2)/(r - 1) = 1/(r - 1) > 0` (so `r = 5` is the exact `C_6`-free maximum `Delta = 2(r - 1) = 8`!).
