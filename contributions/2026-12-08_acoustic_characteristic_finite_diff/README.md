# Cycle #2198 — Acoustic Riemann Characteristic & Centered Difference Telescoping (`arXiv:2612.11280`)

- **Paper:** Dennis G. Wilson, Robert Tjarko Lange, Aravinth Kulanthaivelu, Stefania Druga, *Programmatic Discovery of Physical Dynamics*, [`arXiv:2612.11280`](https://arxiv.org/abs/2612.11280) (`cs.AI`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_acoustic_characteristic_finite_diff.py`](./verify_acoustic_characteristic_finite_diff.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/AcousticCharacteristicFiniteDiff.lean`](./lean/AcousticCharacteristicFiniteDiff.lean)

## Verified Core Results
1. **Riemann Interface Pressure Characteristic (`P^* = P_c - Z u_c`):** Exact linear checks on acoustic characteristic reconstruction $P^* + Z u_c = P_c$ and wave-impedance sign bounds.
2. **Staggered Centered Spatial Derivative Telescoping (`eq:dxP`):** Exact discrete verification that centered finite differences $\frac{1}{2}(P_{i+1,j} - P_{i-1,j})$ recover constant pressure slope $g\,\Delta x$ exactly on affine profiles $P_i = P_0 + i\,g\,\Delta x$ and sum via alternating checkerboard telescoping.
