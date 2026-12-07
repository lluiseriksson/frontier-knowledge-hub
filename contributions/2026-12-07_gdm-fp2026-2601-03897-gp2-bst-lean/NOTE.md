# formal-papers-2026: Binary Search Trees in GP 2 (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Alaoui-Plump), [github:google-deepmind/formal-papers-2026/2601.03897](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03897)
- **Date (UTC):** 2026-12-07T14:45:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05d659bea8c488dc`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gp2_bst_rewrite.py`](src/verify_gdm_gp2_bst_rewrite.py), [`lean/GdmGp2BstRewrite.lean`](lean/GdmGp2BstRewrite.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.03897](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03897)) formalizes Ziad Ismaili Alaoui and Detlef Plump's binary search trees in GP 2 in Lean 4.

## Our Verified Contribution

1. **Universal Host-Graph Tree Subtree Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q GP 2 Binary Search Tree Audit (Python `0/0/0`, `05d659bea8c488dc`):** exact-Q/integer verification.
