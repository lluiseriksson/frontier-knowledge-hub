# AV1 Non-Rectangular Shape-Adaptive Orthogonal Transforms: Constructive Lean 4 Wedge-Cut GFT Dirichlet Energy Decomposition & Arbitrary-Length Parseval Conservation

- **Original Paper:** Priyanka Das, Tim Classen, Jan Schneider & Mathias Wien, [arXiv:2612.02159](https://arxiv.org/abs/2612.02159)
- **Date (UTC):** 2026-12-03T02:44:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2fb12ca1c9f18007`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_av1_shape_adaptive_transforms.py`](src/verify_av1_shape_adaptive_transforms.py), [`lean/AV1ShapeAdaptiveTransforms.lean`](lean/AV1ShapeAdaptiveTransforms.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Priyanka Das, Tim Classen, Jan Schneider, and Mathias Wien ([arXiv:2612.02159](https://arxiv.org/abs/2612.02159), *Non-Rectangular Residual Coding with Shape-Adaptive Orthogonal Transforms in AV1*) integrate non-rectangular Graph Fourier Transforms (GFT) under unit neighbor correlation and improved Shape-Adaptive DCT (SADCT) into AV1 wedge-mode residual coding, achieving BD-rate gains up to -0.10%.

## Our Verified Contribution

1. **AV1 Wedge-Cut GFT Dirichlet Energy Decomposition, Exact Boundary Jump Penalty & Arbitrary-Length Orthogonal Parseval (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively for ANY finite pixel graph and arbitrary non-rectangular mask size `m`: (a) Graph Laplacian Dirichlet energy `E_G(x) = sum_{(u,v)} (x_u - x_v)^2 >= 0` with exact DC zero-mode `E_G(c) = 0`; (b) exact AV1 wedge-partition decomposition `E_rect(x) = E_{V1}(x) + E_{V2}(x) + E_cut(x) >= E_{V1}(x) + E_{V2}(x)`, proving unconditionally that splitting rectangular TX along the wedge cut never increases AC Dirichlet energy; (c) exact piecewise-constant jump gap: NR-GFT incurs `0` AC energy whereas rectangular TX pays `|E_cut| * (a - b)^2`; and (d) exact cleared Householder Parseval energy conservation `||H_v(x)||_2^2 = (v.v)^2 ||x||_2^2` for arbitrary vector lengths `m`.
2. **AV1 4x4 Wedge-Partition & 2D Separable SADCT Exact Audit (Python `0/0/0`):** Audits 6 AV1 4x4 wedge geometries (`diag_main`, `diag_anti`, `steep_left`, `steep_right`, `shallow_top`, `corner_L`) against explicit `L = D - A` matrix products plus exact 2D separable row-then-column SADCT Frobenius energy preservation.
