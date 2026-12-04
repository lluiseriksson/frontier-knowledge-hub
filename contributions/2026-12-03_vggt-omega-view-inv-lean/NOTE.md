# Beyond Correspondence: Cross-View Robot State Geometric Similarity from VGGT-${\Omega}$: Constructive Lean 4 Universal cross-view invariance theorem proving squared state displacement `((x2 + s) - (x1 + s))^2 = (x2 - x1)^2` is invariant under arbitrary viewpoint translation `s` and symmetric in `(x1, x2)`

- **Original Paper:** Tsun-Yi Yang, Ishan Khatri, Michael Arthur Leopold Pearce, Jarrod Lewis Williams, Thomas J. Cashman, [arXiv:2612.03699](https://arxiv.org/abs/2612.03699)
- **Date (UTC):** 2026-12-04T02:34:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23e9353a7efc97fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vggt_omega_view_inv.py`](src/verify_vggt_omega_view_inv.py), [`lean/VggtOmegaViewInv.lean`](lean/VggtOmegaViewInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tsun-Yi Yang, Ishan Khatri, Michael Arthur Leopold Pearce, Jarrod Lewis Williams, Thomas J. Cashman ([arXiv:2612.03699](https://arxiv.org/abs/2612.03699), *Beyond Correspondence: Cross-View Robot State Geometric Similarity from VGGT-${\Omega}$*) study Beyond Correspondence: Cross-View Robot State Geometric Similarity from VGGT-${\Omega}$.

## Our Verified Contribution

1. **Universal cross-view invariance theorem proving squared state displacement `((x2 + s) - (x1 + s))^2 = (x2 - x1)^2` is invariant under arbitrary viewpoint translation `s` and symmetric in `(x1, x2)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VGGT-Omega Cross-View Translation-Invariant Geometric Distance) (Python `0/0/0`, `23e9353a7efc97fb`):** exact-Q/integer verification.
