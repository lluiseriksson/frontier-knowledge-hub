# Cycle #2153 — Electroweak Sphaleron Yang-Mills Curvature & Higgs Vacuum (`arXiv:2612.11452`)

- **Paper:** Hendrik Mennenga, Jutta Kunz, Yakov Shnir, *Fermionic Backreaction on Gravitating Electroweak Sphalerons*, [`arXiv:2612.11452`](https://arxiv.org/abs/2612.11452) (`hep-th`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_sphaleron_electroweak_yang_mills_curvature.py`](./verify_sphaleron_electroweak_yang_mills_curvature.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SphaleronElectroweakYangMillsCurvature.lean`](./lean/SphaleronElectroweakYangMillsCurvature.lean)

## Verified Core Results
1. **Non-Abelian SU(2) Field Strength (`W^a_{mu nu}`):** Exact antisymmetry $W^a_{\mu\nu} = -W^a_{\nu\mu}$ including commutator term $g_{\mathrm{YM}} \epsilon^{abc} W^b_\mu W^c_\nu$ via explicit 3-component SU(2) cross-product evaluation.
2. **Electroweak Higgs Symmetry-Breaking Potential:** Exact verification of $\lambda (\Phi^\dagger \Phi - v^2/2)^2 \ge 0$ vanishing strictly on the Higgs vacuum manifold $|\Phi|^2 = v^2/2$.
