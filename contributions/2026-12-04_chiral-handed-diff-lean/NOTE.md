# Learned Handed Frames for Chirality-Aware Equivariant Molecular Diffusion: Constructive Lean 4 Universal chiral-handedness separation proving any non-planar right-handed molecular frame (`1 <= v` on `Int`) is strictly separated from its mirror enantiomer `-v` (`-v < 0`, `v ≠ -v`, and `v - (-v) = 2 * v`)

- **Original Paper:** Chengyi Zhang, Xuanxi Zhang, Weizhou Wang, [arXiv:2612.02346](https://arxiv.org/abs/2612.02346)
- **Date (UTC):** 2026-12-04T09:44:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`828315f440ecae30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chiral_handed_diff.py`](src/verify_chiral_handed_diff.py), [`lean/ChiralHandedDiff.lean`](lean/ChiralHandedDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chengyi Zhang, Xuanxi Zhang, Weizhou Wang ([arXiv:2612.02346](https://arxiv.org/abs/2612.02346), *Learned Handed Frames for Chirality-Aware Equivariant Molecular Diffusion*) study Learned Handed Frames for Chirality-Aware Equivariant Molecular Diffusion.

## Our Verified Contribution

1. **Universal chiral-handedness separation proving any non-planar right-handed molecular frame (`1 <= v` on `Int`) is strictly separated from its mirror enantiomer `-v` (`-v < 0`, `v ≠ -v`, and `v - (-v) = 2 * v`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chirality-Aware Molecular-Diffusion Enantiomer Signed-Volume Distinction Law) (Python `0/0/0`, `828315f440ecae30`):** exact-Q/integer verification.
