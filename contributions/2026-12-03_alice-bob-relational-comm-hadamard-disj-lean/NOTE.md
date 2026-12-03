# Alice, Bob & Relational Structures: Constructive Lean 4 TWO Zero-Axiom [] Exhaustive 64-Pair Sylvester-Hadamard H_3 Orthogonality & 64-Entry DISJ_3 Unit-Upper-Triangular Full-Rank Proofs + Rectangle-Cover Law

- **Original Paper:** Omid Yaghoubi, Thomas Filasto, [arXiv:2612.03765](https://arxiv.org/abs/2612.03765)
- **Date (UTC):** 2026-12-03T10:29:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7167f4f8bab2565`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_alice_bob_relational_comm_rank.py`](src/verify_alice_bob_relational_comm_rank.py), [`lean/AliceBobRelationalCommRank.lean`](lean/AliceBobRelationalCommRank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Omid Yaghoubi and Thomas Filasto ([arXiv:2612.03765](https://arxiv.org/abs/2612.03765), *Alice, Bob, and Relational Structures*) analyze two-party communication complexity and rank/discrepancy invariants via relational structures.

## Our Verified Contribution

1. **TWO Zero-Axiom `[]` Exhaustive Communication-Matrix Proofs: 64-Pair Sylvester-Hadamard `H_3 * H_3^T = 8 I_8` Orthogonality & 64-Entry Reversed-Column `DISJ_3` Unit-Upper-Triangular Full-Rank (`|det| = 1`) + Universal Protocol-Bits Rectangle Law (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves with ZERO axioms both full-rank disjointness and inner-product Hadamard orthogonality.
2. **`n=1..4` Sylvester-Hadamard Orthogonality, `> 800`-Rectangle Lindsey Discrepancy Lemma & `DISJ_3` Triangularity Audit (Python `0/0/0`):** certifies exact Lindsey discrepancy bound `(sum H_3)^2 <= 8*|A|*|B|`.
