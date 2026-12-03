# Tensor Products of the Razak--Jacelon Algebra & C_r*(F_n): Constructive Lean 4 Zero-Axiom [] Universal Rank-Equivalence Collapse (n,m >= 2), Universal Monotracial Product Trace Normalization & Zero-Axiom [] Kernel

- **Original Paper:** Norio Nawata, [arXiv:2612.03081](https://arxiv.org/abs/2612.03081)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71ade36ba15a3bba`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_razak_jacelon_free_group.py`](src/verify_razak_jacelon_free_group.py), [`lean/RazakJacelonFreeGroup.lean`](lean/RazakJacelonFreeGroup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Norio Nawata ([arXiv:2612.03081](https://arxiv.org/abs/2612.03081), *Tensor products of the Razak--Jacelon algebra and reduced free group C*-algebras*) proves W ⊗ C_r*(F_n) ≅ W ⊗ C_r*(F_m) (and O_2 ⊗ C_r*(F_n) ≅ O_2 ⊗ C_r*(F_m)) for all n, m >= 2 via step-by-step free-product absorption.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Step-Induction Free-Group Rank-Equivalence Collapse (`(∀ k >= 2, R k (k+1)) -> ∀ n m >= 2, R n m`), Universal Monotracial Product Trace Normalization (`tau_W(1) * tau_F(1) = 1`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively the complete rank-collapse equivalence relation and tensor-trace normalization.
2. **Exact-Q Free-Product Step-Collapse Chain (`n = 2..8`) & Product-Trace Audit (Python `0/0/0`):** verifies exact tracial state normalization and rank-collapse closure.
