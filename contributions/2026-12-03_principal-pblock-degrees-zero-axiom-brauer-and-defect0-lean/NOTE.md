# Principal p-Blocks with Exactly One p-Divisible Character Degree: Zero-Axiom [] Lean 4 Brauer Central-Character Congruence Kernel (S_3, D_8, S_4), Burnside Sums & p-Group Defect-0 Obstruction

- **Original Paper:** Fuming Jiang & Yu Zeng, [arXiv:2612.03918](https://arxiv.org/abs/2612.03918)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bbc4c05cc3939a84`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_principal_pblock_degrees.py`](src/verify_principal_pblock_degrees.py), [`lean/PrincipalPBlockDegrees.lean`](lean/PrincipalPBlockDegrees.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fuming Jiang and Yu Zeng ([arXiv:2612.03918](https://arxiv.org/abs/2612.03918), *Principal `p`-blocks with exactly one irreducible character of degree divisible by `p`*) classify finite groups whose principal `p`-block `B_0(G)` contains exactly one irreducible character of degree divisible by `p`, showing their Sylow `p`-subgroups and cyclic outer automizers when Sylow `p`-subgroups are non-normal.

## Our Verified Contribution

1. **Zero-Axiom `[]` Brauer Principal `p`-Block Kernel Verification (`S_3, D_8, S_4`), 7-Group Burnside Sums & `p`-Group Defect-0 Obstruction (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** Burnside degree-squared sum `sum chi(1)^2 = |G|` across seven landmark groups (`S_3, D_8, A_4, S_4, GL_2(F_3), A_5, PSL(2, 7)`); (b) **ZERO-AXIOM `[]`** exact Brauer central-character congruence `|C_j| * chi(g_j) / chi(1) == |C_j| (mod p)` directly on full character tables certifying `k_+(B_0(S_3, 2)) = 0` (2-defect-0 separation!), `k_+(B_0(D_8, 2)) = 1`, `k_+(B_0(S_4, 2)) = 1`, and `k_+(B_0(S_4, 3)) = 0`; and (c) universal proof that NO `p`-group of order `p^a` (`p >= 2, a >= 1`) admits a `p`-defect-0 irreducible character (`p^a <= d -> d^2 >= p^{2a} > p^a`).
2. **Exact Character-Table Orthogonality & Principal `p`-Block Audit (`S_3, D_8, S_4, A_5, PSL(2,7), GL_2(F_3)`) (Python `0/0/0`):** Checks full row/column orthogonality, central-character integrality, `k_+(B_0) = 1` witnesses (`D_8`, `S_4`, `PSL(2, 7)` at `p = 2`), and defect-0 exclusion (`S_3` at `p = 2`, `S_4` at `p = 3`, `A_5` at `p = 2, 3, 5`).
