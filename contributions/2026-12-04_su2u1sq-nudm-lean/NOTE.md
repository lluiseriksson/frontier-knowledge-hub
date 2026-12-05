# Neutrino Masses, Dark Matter, and Collider Constraints in a $\mathbf{[SU(2)\times U(1)]^{2}}$ Model: Constructive Lean 4 Universal Extended-Electroweak Generator Split proving doubled electroweak gauge sector rank `gTot` split between visible Standard Model `SU(2)_1 x U(1)_1` generators `gSm` and heavy hidden-sector partners `1 <= gExt` (`gSm + gExt = gTot`) satisfies `gSm < gTot` and `gTot - gSm = gExt`.

- **Original Paper:** Amine Ahriche, Nabil Baouche, Aldo Deandrea et al., [arXiv:2611.41882](https://arxiv.org/abs/2611.41882)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ef405eb609cfe48`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_su2u1sq_nudm.py`](src/verify_su2u1sq_nudm.py), [`lean/Su2u1sqNudm.lean`](lean/Su2u1sqNudm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amine Ahriche, Nabil Baouche, Aldo Deandrea et al. ([arXiv:2611.41882](https://arxiv.org/abs/2611.41882), *Neutrino Masses, Dark Matter, and Collider Constraints in a $\mathbf{[SU(2)\times U(1)]^{2}}$ Model*) study Neutrino Masses, Dark Matter, and Collider Constraints in a $\mathbf{[SU(2)\times U(1)]^{2}}$ Model.

## Our Verified Contribution

1. **Universal Extended-Electroweak Generator Split proving doubled electroweak gauge sector rank `gTot` split between visible Standard Model `SU(2)_1 x U(1)_1` generators `gSm` and heavy hidden-sector partners `1 <= gExt` (`gSm + gExt = gTot`) satisfies `gSm < gTot` and `gTot - gSm = gExt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Product-Group [SU(2)xU(1)]^2 Standard-Model vs Extended Gauge-Boson Rank Identity) (Python `0/0/0`, `3ef405eb609cfe48`):** exact-Q/integer verification.
