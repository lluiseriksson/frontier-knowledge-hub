# Sweep #388 — Rigidity for Weighted Graphs of Commuting-Square Subfactors: Principal-Graph Degree Bounds, Pimsner-Popa 2-Periodicity & Biunitary Hadamard Squares in Lean 4 (`arXiv:2612.02129`)

- **Date (UTC):** 2026-12-02T18:38:19Z
- **Original author(s):** Remus Nicoară & Sorin Popa ([arXiv:2612.02129](https://arxiv.org/abs/2612.02129))
- **Contribution:** `contributions/2026-12-02_commuting-square-subfactor-rigidity-weighted-graphs-and-hadamard-lean` (#370)
- **Verification:** Python `0/0/0` (`bf6161f08a19088b`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Exact Pure-`Q` Algebraic Audit:** verifies eq. (1.5) weighted principal-graph degree/multiplicity bounds, `D_{L+2}^{(1)}` Perron–Frobenius weights at index `4` and tensor product at index `16`, biunitary spin-model Hadamard squares `H_2, H_4`, and Jones spectrum minimal-polynomial brackets.
  - **Constructive Lean 4 Formalization (`4/4` theorems, `0 Classical.choice`, `2` axiom-free):** proves `principal_graph_degree_multiplicity_bound`, `pimsner_popa_two_periodicity_weight`, zero-axiom `hadamard_h4_commuting_square_biunitarity` over `Fin 4`, and zero-axiom `jones_spectrum_brackets_and_index16`.
