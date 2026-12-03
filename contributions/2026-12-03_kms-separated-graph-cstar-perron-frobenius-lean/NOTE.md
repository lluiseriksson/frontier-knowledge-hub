# KMS States for Tame Separated Graph C*-Algebras: Constructive Lean 4 Universal Regular-Graph KMS State, Characteristic-Polynomial Critical Factor & Zero-Axiom [] Supercritical Defect Kernel

- **Original Paper:** Pere Ara, Joan Claramunt, Elizabeth Gillaspy, Fernando Lledo, [arXiv:2612.04191](https://arxiv.org/abs/2612.04191)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`339c345b954db3a4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kms_separated_graph_cstar.py`](src/verify_kms_separated_graph_cstar.py), [`lean/KMSSeparatedGraphCStar.lean`](lean/KMSSeparatedGraphCStar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pere Ara, Joan Claramunt, Elizabeth Gillaspy, and Fernando Lledo ([arXiv:2612.04191](https://arxiv.org/abs/2612.04191), *KMS states for tame separated graph C*-algebras: quasi-invariant probability measures*) characterize KMS states on tame separated graph `C*`-algebras via quasi-invariant probability measures.

## Our Verified Contribution

1. **Universal `d`-Regular Graph Uniform KMS Eigenvector Theorem, Universal 2-Vertex Critical Characteristic Factorization `(t-1)(t-2)-6 = (t-4)(t+1)` & Zero-Axiom `[]` Critical/Supercritical KMS Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `A*m = d*m` for regular graphs, proves exact critical inverse temperature `lambda_PF = 4`, and certifies both critical `m=(2/5, 3/5)` and supercritical `lambda = 5` positive boundary defect with zero axioms.
2. **3-Vertex Regular, 2-Vertex Non-Uniform `lambda_PF = 4`, Supercritical Toeplitz-KMS & Cocycle Audit (Python `0/0/0`):** certifies exact probability normalization and positive supercritical defect `(1/10, 1/10)`.
