# Slow modulation of pulsar timing signals from interacting ultralight dark matter fields: Constructive Lean 4 Universal Slow-Modulation Sideband Symmetry proving slow ULDM beat frequency `1 <= dW < wDM` splits carrier `wDM` into `(wDM - dW, wDM + dW)` with sideband width `(wDM + dW) - (wDM - dW) = 2 * dW` and carrier sum `(wDM - dW) + (wDM + dW) = 2 * wDM`.

- **Original Paper:** Doyoung Kim, Yechan Kim, Hye-Sung Lee, [arXiv:2612.05035](https://arxiv.org/abs/2612.05035)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`84908506ff2360b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uldm_pta_mod.py`](src/verify_uldm_pta_mod.py), [`lean/UldmPtaMod.lean`](lean/UldmPtaMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Doyoung Kim, Yechan Kim, Hye-Sung Lee ([arXiv:2612.05035](https://arxiv.org/abs/2612.05035), *Slow modulation of pulsar timing signals from interacting ultralight dark matter fields*) study Slow modulation of pulsar timing signals from interacting ultralight dark matter fields.

## Our Verified Contribution

1. **Universal Slow-Modulation Sideband Symmetry proving slow ULDM beat frequency `1 <= dW < wDM` splits carrier `wDM` into `(wDM - dW, wDM + dW)` with sideband width `(wDM + dW) - (wDM - dW) = 2 * dW` and carrier sum `(wDM - dW) + (wDM + dW) = 2 * wDM`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Interacting Ultralight Dark-Matter Pulsar-Timing Sideband Splitting) (Python `0/0/0`, `84908506ff2360b4`):** exact-Q/integer verification.
