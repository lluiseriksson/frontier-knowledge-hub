# Prescribed Ricci-Foster Curvature Flow on Graphs: Constructive Lean 4 Topological Gauss-Bonnet Sum Rule (= 1), Exact C_n / K_n Curvatures & Convex Gradient Flow Dissipation

- **Original Paper:** Wenhuang Chen & Bobo Hua, [arXiv:2612.01850](https://arxiv.org/abs/2612.01850)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5c76a23c0a0259f4`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_ricci_foster_graph_flow.py`](src/verify_ricci_foster_graph_flow.py), [`lean/RicciFosterGraphFlow.lean`](lean/RicciFosterGraphFlow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenhuang Chen and Bobo Hua ([arXiv:2612.01850](https://arxiv.org/abs/2612.01850), *On the prescribed Ricci-Foster curvature flow on graphs*) introduce a prescribed Ricci-Foster curvature flow on weighted graphs defined via effective resistance and prove its convergence whenever the prescribed curvature is attainable by realizing the flow as the negative gradient flow of a convex functional.

## Our Verified Contribution

1. **Topological Ricci-Foster Gauss-Bonnet Constraint (`sum kappa_RF = 1`), Exact `C_n`/`K_n` Curvatures & Gradient Flow Dissipation (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) exact topological Gauss-Bonnet sum rule: combining vertex-degree normalization `sum_{e=(u,v)} (1/d_u + 1/d_v) = |V|` with Foster's First Theorem `sum_e c_e R_e = |V| - 1` yields **`sum_{e in E} kappa_RF(e) = 1`** identically on every connected graph (universal attainability obstruction!); (b) exact cycle graph `C_n` (`n >= 3`) Ricci-Foster curvature `kappa_RF = 1/n > 0` summing to `1`; (c) exact complete graph `K_n` (`n >= 3`) Ricci-Foster curvature `kappa_RF = 2/(n*(n-1)) > 0` summing to `1`; and (d) exact negative gradient flow energy dissipation identity `2(F(x) - F(x')) = eta*(2 - a*eta)*g^2 >= 0` for `0 <= eta <= 2/a`.
2. **Exact Grounded-Laplacian Effective-Resistance & Foster Audit across 16 Weighted Graphs (Python `0/0/0`):** Solves exact rational Laplacian systems via Gaussian elimination over `Fraction` on 16 weighted graphs (trees `P_5, K_{1,4}`, cycles `C_3..C_8`, complete `K_3..K_6`, non-uniform weighted `K_4`, house, and prism), verifying Foster's sum `|V|-1` and `sum kappa_RF == 1` identically.
