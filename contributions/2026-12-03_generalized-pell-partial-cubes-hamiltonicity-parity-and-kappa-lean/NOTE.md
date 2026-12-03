# Hamiltonicity of Generalized Pell Graphs & Connectivity of Four Partial-Cube Families: Zero-Axiom [] Lean 4 Bipartite Parity Necessity, All-n Pell Parity Iff & Asymmetric Matched Sum Bound

- **Original Paper:** Zhaoman Huang, Yan-Ting Xie & Shou-Jun Xu, [arXiv:2612.03425](https://arxiv.org/abs/2612.03425)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a1d4af1fb3ac3b7`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_generalized_pell_partial_cubes.py`](src/verify_generalized_pell_partial_cubes.py), [`lean/GeneralizedPellPartialCubes.lean`](lean/GeneralizedPellPartialCubes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaoman Huang, Yan-Ting Xie, and Shou-Jun Xu ([arXiv:2612.03425](https://arxiv.org/abs/2612.03425), *Hamiltonicity of generalized Pell graphs and the connectivity of four classes of partial cubes*) resolve two open problems of Irsic-Klavzar-Tan (2023): proving `Pi_{n, k}` is Hamiltonian iff `n >= 3` and its order is even, and introducing asymmetric matched sums to prove `kappa(G) = lambda(G) = delta(G)` for generalized Pell graphs, Munarini graphs, metallic cubes, and Horadam cubes.

## Our Verified Contribution

1. **Zero-Axiom `[]` Bipartite Even-Order Necessity, All-`n` Pell Parity Equivalence & Asymmetric Matched Sum Degree Floor (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** necessity of even order for any Hamiltonian partial cube (balanced bipartition `|V_0| = |V_1|` forces `|V| = 2 * |V_0|`); (b) exact all-`n` parity equivalence `|V(Pi_n)| % 2 = 0 <-> n % 2 = 1` by structural induction on `P(n+2) = 2*P(n+1) + P(n)`; and (c) asymmetric matched sum minimum-degree envelope `min(d_1 + 1, d_2) <= delta <= min(d_1 + 1, d_2 + 1)`.
2. **Explicit `Pi_3` Hamiltonian Cycle, Horadam 36-Regime Parity & Exact `kappa == delta` Audit (Python `0/0/0`):** Constructs `Pi_1..Pi_5` directly as partial cubes, certifies an explicit 12-vertex Hamiltonian cycle on `Pi_3`, verifies `kappa == delta` on `Pi_1..Pi_3` and Fibonacci cubes `Gamma_1..Gamma_4`, and classifies mod-2 parity across all 36 Horadam `(a, b)` regimes.
