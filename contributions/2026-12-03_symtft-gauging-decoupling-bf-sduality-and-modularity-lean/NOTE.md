# Decoupling Dynamics & SymTFT Gauging Limits: Constructive Lean 4 Zero-Axiom [] Universal BF Braiding/S-Duality, Electric/Magnetic Lagrangian Boundaries & Z_5/Z_6 Modularity Kernel

- **Original Paper:** Andrea Antinucci & Oscar Lewis, [arXiv:2611.17327](https://arxiv.org/abs/2611.17327)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9dfc171363e295e7`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_symtft_gauging_decoupling.py`](src/verify_symtft_gauging_decoupling.py), [`lean/SymTFTGaugingDecoupling.lean`](lean/SymTFTGaugingDecoupling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Antinucci and Oscar Lewis ([arXiv:2611.17327](https://arxiv.org/abs/2611.17327), *Decoupling Dynamics: A Tale of Two Limits*) show that the distinct SymTFTs of a `d`-dimensional QFT before and after dynamical gauging of a continuous Abelian symmetry arise as distinct decoupling limits.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal BF-SymTFT Braiding Symmetry & Electric-Magnetic Gauging S-Duality + Lagrangian Boundary Laws & `Z_5/Z_6` Modularity Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for ALL `N : Nat`: (a) **ZERO-AXIOM `[]`** universal symmetry of BF braiding `B((e_1,m_1),(e_2,m_2)) = (e_1 m_2 + m_1 e_2) % N` AND invariance of both `B` and spin `theta(e, m) = (e*m) % N` under electric-magnetic gauging swap `S(e, m) = (m, e)`; (b) universal Dirichlet (`L_e`) and Neumann (`L_m`) Lagrangian boundary trivial-braiding & charge-detection laws; and (c) **ZERO-AXIOM `[]`** exhaustive modularity kernel on `D(Z_5)` (25 lines) and `D(Z_6)` (36 lines).
2. **Exhaustive `D(Z_N)` (`N = 2..12`) Modularity, Maximality & `Z_4` Dyonic Boundary Audit (Python `0/0/0`):** Verifies unique transparent line `(0,0)`, maximal Lagrangian subgroups `L_e, L_m`, S-duality swap, and the `Z_4` dyonic Lagrangian subgroup.
