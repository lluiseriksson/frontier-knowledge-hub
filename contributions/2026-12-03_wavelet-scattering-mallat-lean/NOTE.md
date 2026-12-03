# On Mallat's Conjecture for Wavelet Scattering: Constructive Lean 4 Universal Tight-Frame Layerwise L^2 Energy Conservation Bound, Depth-2 Frequency-Rise Ratio Transitivity & Zero-Axiom [] Kernel

- **Original Paper:** Max Getter, S. Ivan Trapasso, [arXiv:2612.01627](https://arxiv.org/abs/2612.01627)
- **Date (UTC):** 2026-12-03T14:18:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e9f855b99b686452`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_wavelet_scattering_mallat.py`](src/verify_wavelet_scattering_mallat.py), [`lean/WaveletScatteringMallat.lean`](lean/WaveletScatteringMallat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Max Getter and S. Ivan Trapasso ([arXiv:2612.01627](https://arxiv.org/abs/2612.01627), *On Mallat's conjecture for path continuity in nonwindowed wavelet scattering*) disprove continuity at the empty path in nonwindowed scattering while proving tight-frame windowed L^2 conservation and a depth-2 frequency-rise dichotomy.

## Our Verified Contribution

1. **Universal Tight-Frame Windowed Scattering Layerwise Energy Bound (`E0, E1, E2 >= 0, E0 + E1 + E2 = Etot -> E0, E1, E2, E1+E2 <= Etot`), Universal Depth-2 Frequency-Rise Ratio Bound & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact tight-frame energy containment and bounded frequency-rise transitivity.
2. **Exact-Q Tight-Frame Layerwise Energy & Frequency-Rise Audit (Python `0/0/0`):** verifies exact conservation.
