# Power Response of Air-Clad Polypropylene Terahertz Waveguides to Localized Heating: Constructive Lean 4 Universal waveguide-power conservation proving under `pTx + pLoss = pIn`, zero thermal attenuation (`pLoss = 0`) holds IFF output THz power equals input power (`pTx = pIn`)

- **Original Paper:** Wenbo Liu, Boquan Xu, Xiaoxiang Li, Kefeng Huang, Peian Li, Bailiang Liu, [arXiv:2612.01401](https://arxiv.org/abs/2612.01401)
- **Date (UTC):** 2026-12-04T07:17:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6847deb996701ada`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_thz_pp_waveg.py`](src/verify_thz_pp_waveg.py), [`lean/ThzPpWaveg.lean`](lean/ThzPpWaveg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenbo Liu, Boquan Xu, Xiaoxiang Li, Kefeng Huang, Peian Li, Bailiang Liu ([arXiv:2612.01401](https://arxiv.org/abs/2612.01401), *Power Response of Air-Clad Polypropylene Terahertz Waveguides to Localized Heating*) study Power Response of Air-Clad Polypropylene Terahertz Waveguides to Localized Heating.

## Our Verified Contribution

1. **Universal waveguide-power conservation proving under `pTx + pLoss = pIn`, zero thermal attenuation (`pLoss = 0`) holds IFF output THz power equals input power (`pTx = pIn`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Air-Clad Polypropylene Terahertz-Waveguide Thermal-Power Conservation) (Python `0/0/0`, `6847deb996701ada`):** exact-Q/integer verification.
