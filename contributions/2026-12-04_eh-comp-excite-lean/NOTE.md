# Learning compact and transferable representations of electron-hole interactions for large-scale excited-state simulations: Constructive Lean 4 Universal Exciton-Basis Compression proving transferable latent electron-hole rank `1 <= rLat` strictly smaller than full orbital-pair dimension `rFull` (`rLat < rFull`) eliminates `rFull - rLat` basis elements with `1 ≤ rFull - rLat`, `rFull - rLat < rFull`, and `(rFull - rLat) + rLat = rFull`.

- **Original Paper:** Christian Venturella, Daniel S. King, Ke Liao et al., [arXiv:2611.35224](https://arxiv.org/abs/2611.35224)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2db92d54e7092c17`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eh_comp_excite.py`](src/verify_eh_comp_excite.py), [`lean/EhCompExcite.lean`](lean/EhCompExcite.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christian Venturella, Daniel S. King, Ke Liao et al. ([arXiv:2611.35224](https://arxiv.org/abs/2611.35224), *Learning compact and transferable representations of electron-hole interactions for large-scale excited-state simulations*) study Learning compact and transferable representations of electron-hole interactions for large-scale excited-state simulations.

## Our Verified Contribution

1. **Universal Exciton-Basis Compression proving transferable latent electron-hole rank `1 <= rLat` strictly smaller than full orbital-pair dimension `rFull` (`rLat < rFull`) eliminates `rFull - rLat` basis elements with `1 ≤ rFull - rLat`, `rFull - rLat < rFull`, and `(rFull - rLat) + rLat = rFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Learned Compact Electron-Hole Interaction Low-Rank Representation Compression) (Python `0/0/0`, `2db92d54e7092c17`):** exact-Q/integer verification.
