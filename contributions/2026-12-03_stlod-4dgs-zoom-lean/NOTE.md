# STLoD-GS: Spatio-Temporal Level-of-Detail 4D Gaussian Splatting via On-Demand Test-Time Densification: Constructive Lean 4 Universal LoD-densification sandwich proving on-demand ROI splitting (`1 <= r <= g`) boosts zoomed-region Gaussian count strictly above base (`b < b + r`) while saving exact `g - r` Gaussians relative to uniform global densification `b + g`

- **Original Paper:** Sangwoon Kwak, Weeyoung Kwon, Jun Young Jeong, Won-Sik Cheong, Hyon-Gon Choo, Jihyong Oh, [arXiv:2612.03230](https://arxiv.org/abs/2612.03230)
- **Date (UTC):** 2026-12-04T04:51:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7be954fa28a99a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stlod_4dgs_zoom.py`](src/verify_stlod_4dgs_zoom.py), [`lean/Stlod4dgsZoom.lean`](lean/Stlod4dgsZoom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sangwoon Kwak, Weeyoung Kwon, Jun Young Jeong, Won-Sik Cheong, Hyon-Gon Choo, Jihyong Oh ([arXiv:2612.03230](https://arxiv.org/abs/2612.03230), *STLoD-GS: Spatio-Temporal Level-of-Detail 4D Gaussian Splatting via On-Demand Test-Time Densification*) study STLoD-GS: Spatio-Temporal Level-of-Detail 4D Gaussian Splatting via On-Demand Test-Time Densification.

## Our Verified Contribution

1. **Universal LoD-densification sandwich proving on-demand ROI splitting (`1 <= r <= g`) boosts zoomed-region Gaussian count strictly above base (`b < b + r`) while saving exact `g - r` Gaussians relative to uniform global densification `b + g` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (STLoD-GS On-Demand ROI 4D-Gaussian Densification Sandwich Bound) (Python `0/0/0`, `c7be954fa28a99a3`):** exact-Q/integer verification.
