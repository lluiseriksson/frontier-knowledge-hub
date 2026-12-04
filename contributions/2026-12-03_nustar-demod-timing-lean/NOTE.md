# A mock-event framework for demodulation timing analyses: Reanalysis of a NuSTAR observation of 1E 1547.0-5408: Constructive Lean 4 Universal two-phase pulse decomposition proving peak-over-trough pulsed photon excess (`cPeak - cTrough`) plus twice the unpulsed baseline (`2 * cTrough`) equals exact total counts (`cPeak + cTrough`) whenever `cTrough <= cPeak`

- **Original Paper:** Chushu Qu, Kazuo Makishima, Yudai Suwa, Teruaki Enoto, [arXiv:2612.01069](https://arxiv.org/abs/2612.01069)
- **Date (UTC):** 2026-12-04T07:17:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`729a47e6dc4f8b5a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nustar_demod_timing.py`](src/verify_nustar_demod_timing.py), [`lean/NustarDemodTiming.lean`](lean/NustarDemodTiming.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chushu Qu, Kazuo Makishima, Yudai Suwa, Teruaki Enoto ([arXiv:2612.01069](https://arxiv.org/abs/2612.01069), *A mock-event framework for demodulation timing analyses: Reanalysis of a NuSTAR observation of 1E 1547.0-5408*) study A mock-event framework for demodulation timing analyses: Reanalysis of a NuSTAR observation of 1E 1547.0-5408.

## Our Verified Contribution

1. **Universal two-phase pulse decomposition proving peak-over-trough pulsed photon excess (`cPeak - cTrough`) plus twice the unpulsed baseline (`2 * cTrough`) equals exact total counts (`cPeak + cTrough`) whenever `cTrough <= cPeak` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NuSTAR Demodulation-Timing Phase-Folded Photon-Excess Identity) (Python `0/0/0`, `729a47e6dc4f8b5a`):** exact-Q/integer verification.
