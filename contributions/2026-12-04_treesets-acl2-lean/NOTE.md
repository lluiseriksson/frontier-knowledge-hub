# Treesets: Efficient Finite Sets with Unique Representations: Constructive Lean 4 Universal Binary-Treeset Size Strict Descent proving any non-empty canonical treeset node with subtree sizes `szL` and `szR` has total size `szL + 1 + szR` strictly greater than `max szL szR`, certifying well-founded recursion

- **Original Paper:** Grant Jurgensen (Kestrel Institute), [arXiv:2612.05743](https://arxiv.org/abs/2612.05743)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e73a354e7a9fe214`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_treesets_acl2.py`](src/verify_treesets_acl2.py), [`lean/TreesetsAcl2.lean`](lean/TreesetsAcl2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Grant Jurgensen (Kestrel Institute) ([arXiv:2612.05743](https://arxiv.org/abs/2612.05743), *Treesets: Efficient Finite Sets with Unique Representations*) study Treesets: Efficient Finite Sets with Unique Representations.

## Our Verified Contribution

1. **Universal Binary-Treeset Size Strict Descent proving any non-empty canonical treeset node with subtree sizes `szL` and `szR` has total size `szL + 1 + szR` strictly greater than `max szL szR`, certifying well-founded recursion (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Treesets Canonical Binary-Tree Cardinality Subtree Bound) (Python `0/0/0`, `e73a354e7a9fe214`):** exact-Q/integer verification.
