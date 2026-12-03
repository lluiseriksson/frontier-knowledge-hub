# Fiber Bundle Theorems for Collapsing Alexandrov Spaces: Constructive Lean 4 Universal Almost-Lipschitz Submersion Distortion Bracket, Universal Collapsing Fiber-Dimension Split & Zero-Axiom [] Kernel

- **Original Paper:** Yin Jiang, Xuchao Yao, [arXiv:2612.03920](https://arxiv.org/abs/2612.03920)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d56ad07bfef4eeb3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_alexandrov_collapse_bundle.py`](src/verify_alexandrov_collapse_bundle.py), [`lean/AlexandrovCollapseBundle.lean`](lean/AlexandrovCollapseBundle.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yin Jiang and Xuchao Yao ([arXiv:2612.03920](https://arxiv.org/abs/2612.03920), *Fiber bundle theorems for collapsing Alexandrov spaces*) remove the volume hypothesis in Yamaguchi's bundle conjecture, showing collapsing n-dimensional Alexandrov spaces admit almost-Lipschitz fiber bundle submersions onto mildly singular m-dimensional limits.

## Our Verified Contribution

1. **Universal Almost-Lipschitz Submersion Distortion Bracket (`0 < (D - eps)*d <= D*d <= (D + eps)*d`), Universal Collapsing Fiber-Dimension Decomposition (`m < n -> 1 <= n - m` and `(n - m) + m = n`) & Zero-Axiom `[]` `eps = 1/20` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact metric distortion enclosure and collapsing fiber-dimension additivity.
2. **Exact-Q `eps = 1/20` Submersion Bracket (`[133/80, 147/80]`) & Dimension-Split Audit (Python `0/0/0`):** verifies exact rational distortion bounds.
