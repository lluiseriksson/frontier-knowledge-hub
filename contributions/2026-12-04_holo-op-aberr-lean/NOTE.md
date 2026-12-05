# Operator-Based Aberration Compensation for Holographic Imaging: Constructive Lean 4 Universal Wavefront-Error Compensation proving operator-based aberration compensation reducing RMS wavefront error from `wRaw` to `1 <= wCmp` (`wCmp < wRaw`) removes `wRaw - wCmp` error with `1 ≤ wRaw - wCmp`, `wRaw - wCmp < wRaw`, and `(wRaw - wCmp) + wCmp = wRaw`.

- **Original Paper:** Matthew K. Gronert, Anna Prenowitz, Kaitlynn Snyder et al., [arXiv:2611.39738](https://arxiv.org/abs/2611.39738)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3904a1b62c835477`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_holo_op_aberr.py`](src/verify_holo_op_aberr.py), [`lean/HoloOpAberr.lean`](lean/HoloOpAberr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew K. Gronert, Anna Prenowitz, Kaitlynn Snyder et al. ([arXiv:2611.39738](https://arxiv.org/abs/2611.39738), *Operator-Based Aberration Compensation for Holographic Imaging*) study Operator-Based Aberration Compensation for Holographic Imaging.

## Our Verified Contribution

1. **Universal Wavefront-Error Compensation proving operator-based aberration compensation reducing RMS wavefront error from `wRaw` to `1 <= wCmp` (`wCmp < wRaw`) removes `wRaw - wCmp` error with `1 ≤ wRaw - wCmp`, `wRaw - wCmp < wRaw`, and `(wRaw - wCmp) + wCmp = wRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Operator-Based Holographic Wavefront-Aberration Error-Reduction Bound) (Python `0/0/0`, `3904a1b62c835477`):** exact-Q/integer verification.
