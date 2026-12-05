# Jacobi flavor symmetry from the Siegel boundary: Constructive Lean 4 Universal Siegel Parabolic Rank Split proving Jacobi boundary symmetry generators `gTot` decomposed into modular `SL(2,Z)` generators `gMod` and discrete Heisenberg-elliptic shifts `1 <= gHeis` (`gMod + gHeis = gTot`) satisfies `gMod < gTot` and `gTot - gMod = gHeis`.

- **Original Paper:** Xiang-Gan Liu, [arXiv:2611.37924](https://arxiv.org/abs/2611.37924)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8094315b2aac2b51`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_siegel_jac_flav.py`](src/verify_siegel_jac_flav.py), [`lean/SiegelJacFlav.lean`](lean/SiegelJacFlav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiang-Gan Liu ([arXiv:2611.37924](https://arxiv.org/abs/2611.37924), *Jacobi flavor symmetry from the Siegel boundary*) study Jacobi flavor symmetry from the Siegel boundary.

## Our Verified Contribution

1. **Universal Siegel Parabolic Rank Split proving Jacobi boundary symmetry generators `gTot` decomposed into modular `SL(2,Z)` generators `gMod` and discrete Heisenberg-elliptic shifts `1 <= gHeis` (`gMod + gHeis = gTot`) satisfies `gMod < gTot` and `gTot - gMod = gHeis`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Siegel-Boundary Jacobi Flavor-Symmetry Modular-vs-Heisenberg Generator Split) (Python `0/0/0`, `8094315b2aac2b51`):** exact-Q/integer verification.
