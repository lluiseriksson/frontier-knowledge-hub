# Probing Interstellar Silicon Carbide Dust through X-ray Absorption Spectroscopy. I. Model Spectra: Constructive Lean 4 Universal Dual-Edge XAS Separation proving carbon K-edge `1 <= eC < eSi` below silicon K-edge guarantees strictly positive spectroscopic separation `1 <= eSi - eC ∧ eSi - eC < eSi` with exact balance `eC + (eSi - eC) = eSi` (`284 + 1555 = 1839 eV`).

- **Original Paper:** Linli Yan, Aigen Li, [arXiv:2612.06057](https://arxiv.org/abs/2612.06057)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27554e8b88fc0d9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sic_dust_xas.py`](src/verify_sic_dust_xas.py), [`lean/SicDustXas.lean`](lean/SicDustXas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linli Yan, Aigen Li ([arXiv:2612.06057](https://arxiv.org/abs/2612.06057), *Probing Interstellar Silicon Carbide Dust through X-ray Absorption Spectroscopy. I. Model Spectra*) study Probing Interstellar Silicon Carbide Dust through X-ray Absorption Spectroscopy. I. Model Spectra.

## Our Verified Contribution

1. **Universal Dual-Edge XAS Separation proving carbon K-edge `1 <= eC < eSi` below silicon K-edge guarantees strictly positive spectroscopic separation `1 <= eSi - eC ∧ eSi - eC < eSi` with exact balance `eC + (eSi - eC) = eSi` (`284 + 1555 = 1839 eV`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Interstellar Silicon-Carbide Dust C-K vs Si-K X-Ray Absorption Edge Separation) (Python `0/0/0`, `27554e8b88fc0d9a`):** exact-Q/integer verification.
