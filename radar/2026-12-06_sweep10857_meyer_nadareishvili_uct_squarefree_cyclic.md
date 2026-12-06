# Sweep #10857 — Equivariant UCT for Square-Free Finite Cyclic Actions via Tensor Ring K_G ~= otimes K_{p_i} & Kirchberg Classification (`arXiv:2604.12529`, Cycle #860)

- **Date:** 2026-12-06
- **Paper:** *A universal coefficient theorem for actions of finite cyclic groups of square-free order on C*-algebras*, `arXiv:2604.12529` (`Equivariant KK-Theory, C*-Algebras & Universal Coefficient Theorems`)
- **Contribution:** [#10308 — `contributions/2026-12-06_meyer_nadareishvili_uct_squarefree_cyclic/NOTE.md`](../contributions/2026-12-06_meyer_nadareishvili_uct_squarefree_cyclic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10887` | **Lemma ID:** `LEM-2026-12-06-333316219`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_meyer_nadareishvili_uct_squarefree_cyclic.py`, `-W error`, 450 exact squarefree-lattice/tensor-rank/proj-dim-1 checks, sha256 `d87f374abbedc29af0c4f1dbe675e5dda9a341b6ea000b0f787f03bc53e5fca3`) + Lean 4.36.0 (`MeyerNadareishviliUctSquarefreeCyclic.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d87f374abbedc29af0c4f1dbe675e5dda9a341b6ea000b0f787f03bc53e5fca3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Square-free equivariant UCT (Theorem the:Eqv_UCT): computes KK^G_*(A, C) from Ext^1 and Hom over K_G for A in B^G.
- Tensor decomposition of Kohler rings: K_G ~= otimes_{p|G} K_p gives length-1 projective resolutions for all countable exact modules.
- Kirchberg cocycle classification: U_{C^G}(A) ~= U_{C^G}(C) lifts to KK^G-equivalence and (via Gabe-Szabo) cocycle conjugacy.
