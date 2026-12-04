# StapleBridge: Finite-Support Intervention Control for Stapled Peptide Optimization: Constructive Lean 4 Universal Finite-Support Intervention Bound proving mutating at most `kMut` staple-support residues inside a peptide of length `L = kMut + kFix` preserves at least `kFix = L - kMut` unaltered backbone residues

- **Original Paper:** Jingjie Zhang, Hanqun Cao, Yu Wang, Yinuo Zhang, Chunbin Gu, Pheng Ann Heng, Pranam Chatterjee, [arXiv:2612.05169](https://arxiv.org/abs/2612.05169)
- **Date (UTC):** 2026-12-04T19:00:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`855239083c1ecf6b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_staplebridge_pep.py`](src/verify_staplebridge_pep.py), [`lean/StaplebridgePep.lean`](lean/StaplebridgePep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingjie Zhang, Hanqun Cao, Yu Wang, Yinuo Zhang, Chunbin Gu, Pheng Ann Heng, Pranam Chatterjee ([arXiv:2612.05169](https://arxiv.org/abs/2612.05169), *StapleBridge: Finite-Support Intervention Control for Stapled Peptide Optimization*) study StapleBridge: Finite-Support Intervention Control for Stapled Peptide Optimization.

## Our Verified Contribution

1. **Universal Finite-Support Intervention Bound proving mutating at most `kMut` staple-support residues inside a peptide of length `L = kMut + kFix` preserves at least `kFix = L - kMut` unaltered backbone residues (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (StapleBridge Finite-Support Peptide-Intervention Residue Conservation) (Python `0/0/0`, `855239083c1ecf6b`):** exact-Q/integer verification.
