# Compact Rooted-Tree ILP for Balanced Minimum Evolution: Constructive Lean 4 Universal Binary-Tree Kraft Split Invariance, Unrooted Handshaking Law & Zero-Axiom [] 6-Leaf Pauplin Kernel

- **Original Paper:** Brandon Leahy, Pavel Skums, [arXiv:2612.04269](https://arxiv.org/abs/2612.04269)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`13e11b365c278217`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bme_phylogenetic_pauplin_kraft.py`](src/verify_bme_phylogenetic_pauplin_kraft.py), [`lean/BMEPhylogeneticPauplinKraft.lean`](lean/BMEPhylogeneticPauplinKraft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Brandon Leahy and Pavel Skums ([arXiv:2612.04269](https://arxiv.org/abs/2612.04269), *A Compact Rooted-Tree ILP Formulation for the Balanced Minimum Evolution Problem*) formulate a compact rooted-tree integer linear program for the phylogenetic Balanced Minimum Evolution (BME) problem using Pauplin/Kraft topological weights.

## Our Verified Contribution

1. **Universal Rooted-Binary-Tree Kraft Leaf-Split Invariance (`S + 2^k + 2^k = S + 2^{k+1}`), Universal Unrooted Binary-Tree Handshaking Conservation (`n + 3(n-2) = 2(2n-3)`) & Zero-Axiom `[]` 6-Leaf Snowflake Pauplin Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the inductive Kraft equality `sum 2^{-d_i} = 1` for all rooted binary trees, proves degree conservation for all `n >= 3` unrooted binary trees, and certifies 6-leaf local/global Pauplin weights and `(2n-5)!! = 105` with zero axioms.
2. **5-Topology Rooted Kraft Equality & 6-Leaf Caterpillar + Snowflake Exact Pauplin Tree-Length Recovery Audit (Python `0/0/0`):** certifies exact total tree-length recovery `L_Pauplin(T) = sum w_e = 55` on both distinct 6-leaf topologies.
