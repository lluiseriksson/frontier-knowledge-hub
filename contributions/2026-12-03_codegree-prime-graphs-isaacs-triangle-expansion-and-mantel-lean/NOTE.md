# Upper Bound for the Codegree Graph and Triangle-Free Codegree Graphs: Constructive Lean 4 Divisibility, Zero-Axiom [] A_5/PSL(2,7) Triangle Expansion & Mantel Bound

- **Original Paper:** Samarth Das, Thomas Kunz, Liam May, Merlin Phillips & Yong Yang, [arXiv:2612.02667](https://arxiv.org/abs/2612.02667)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`371192bfd4d3ca73`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_codegree_prime_graphs.py`](src/verify_codegree_prime_graphs.py), [`lean/CodegreePrimeGraphs.lean`](lean/CodegreePrimeGraphs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samarth Das, Thomas Kunz, Liam May, Merlin Phillips, and Yong Yang ([arXiv:2612.02667](https://arxiv.org/abs/2612.02667), *An upper bound for the codegree graph, and triangle-free codegree graphs*) strengthen Isaacs' containment `Delta(G) subseteq Gamma(G)` between element-order and character-codegree prime graphs and advance the classification of finite groups with triangle-free codegree graph `Gamma(G)`.

## Our Verified Contribution

1. **Codegree Divisibility, Zero-Axiom `[]` `A_5`/`PSL(2,7)` Strict Isaacs Triangle Expansion & Mantel Bound (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) fundamental character-codegree divisibility: `cod(chi)*chi(1)*|ker chi| = |G|` forces `cod(chi) | |G|`, `chi(1) | |G|`, and `(cod(chi)*chi(1)) | |G|`; (b) **ZERO-AXIOM `[]`** exact kernel certification of Isaacs' strict triangle creation on `A_5` (`|G|=60`, `Delta` edgeless on `{2,3,5}`, `Gamma = K_3` from codegrees `20, 15, 12`) and `PSL(2, 7)` (`|G|=168`, `Delta` edgeless on `{2,3,7}`, `Gamma = K_3` from `56, 24, 21`) vs triangle-free `S_4`; and (c) exact Mantel extremal identity `4*a*b + (a - b)^2 = (a + b)^2` yielding `4*a*b <= (a + b)^2` for triangle-free prime graphs.
2. **8-Group Exact `Delta(G)` vs `Gamma(G)` Prime-Graph Audit (Python `0/0/0`):** Verifies `sum chi(1)^2 == |G|`, `V(Delta) == V(Gamma)`, `E(Delta) subseteq E(Gamma)`, `3` strict edge expansions (`A_5, S_5, PSL(2, 7)`), and `5` triangle-free Mantel bounds (`S_3, A_4, D_{10}, F_{20}, S_4`).
