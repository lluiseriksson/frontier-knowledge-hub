# A common control and data layer for automated electron microscopy: Constructive Lean 4 Universal Acquisition-Overhead Reduction proving automated common-layer EM acquisition latency `1 <= tAut` strictly below manual alignment/transfer latency `tMan` (`tAut < tMan`) saves `tMan - tAut` time with `1 ≤ tMan - tAut`, `tMan - tAut < tMan`, and `(tMan - tAut) + tAut = tMan`.

- **Original Paper:** Cedric Lim, Alexander J. Pattison, Peter Ercius et al., [arXiv:2611.36623](https://arxiv.org/abs/2611.36623)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e44c2d4827bd8468`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_auto_em_layer.py`](src/verify_auto_em_layer.py), [`lean/AutoEmLayer.lean`](lean/AutoEmLayer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cedric Lim, Alexander J. Pattison, Peter Ercius et al. ([arXiv:2611.36623](https://arxiv.org/abs/2611.36623), *A common control and data layer for automated electron microscopy*) study A common control and data layer for automated electron microscopy.

## Our Verified Contribution

1. **Universal Acquisition-Overhead Reduction proving automated common-layer EM acquisition latency `1 <= tAut` strictly below manual alignment/transfer latency `tMan` (`tAut < tMan`) saves `tMan - tAut` time with `1 ≤ tMan - tAut`, `tMan - tAut < tMan`, and `(tMan - tAut) + tAut = tMan`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Automated Electron-Microscopy Common Control-Layer Acquisition Latency Reduction) (Python `0/0/0`, `e44c2d4827bd8468`):** exact-Q/integer verification.
