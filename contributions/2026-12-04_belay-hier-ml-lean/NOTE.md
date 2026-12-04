# Belay That Token: Free Spatial Priors for Semi-Supervised Hierarchical Multi-Label Classification: Constructive Lean 4 Universal Taxonomy-Hierarchy Consistency proving leaf confidence `pLeaf <= pMid` and ancestor confidence `pMid <= pRoot <= den` enforce transitive hierarchy compliance `pLeaf <= pRoot ∧ den - pRoot <= den - pLeaf`

- **Original Paper:** Dubravko Ćulibrk, Nikola Marić, Filip Josifljević, Boshko Koloski, Dragi Kocev, Marko Pavlović, Sašo Džeroski, [arXiv:2612.05239](https://arxiv.org/abs/2612.05239)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a56d2fef518ed682`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_belay_hier_ml.py`](src/verify_belay_hier_ml.py), [`lean/BelayHierMl.lean`](lean/BelayHierMl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dubravko Ćulibrk, Nikola Marić, Filip Josifljević, Boshko Koloski, Dragi Kocev, Marko Pavlović, Sašo Džeroski ([arXiv:2612.05239](https://arxiv.org/abs/2612.05239), *Belay That Token: Free Spatial Priors for Semi-Supervised Hierarchical Multi-Label Classification*) study Belay That Token: Free Spatial Priors for Semi-Supervised Hierarchical Multi-Label Classification.

## Our Verified Contribution

1. **Universal Taxonomy-Hierarchy Consistency proving leaf confidence `pLeaf <= pMid` and ancestor confidence `pMid <= pRoot <= den` enforce transitive hierarchy compliance `pLeaf <= pRoot ∧ den - pRoot <= den - pLeaf` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hierarchical Multi-Label Classification Taxonomy-Consistency Probability Chain) (Python `0/0/0`, `a56d2fef518ed682`):** exact-Q/integer verification.
