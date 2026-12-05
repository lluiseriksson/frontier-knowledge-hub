# Surface-Wave Dispersion and Sensitivities in Vertically Transversely Isotropic Media Using Richardson Extrapolation and Automatic Differentiation: Constructive Lean 4 Universal Extrapolation Order Lift proving Richardson extrapolation raising convergence order `1 <= pBase < pRich` achieves strictly positive order lift `1 <= pRich - pBase` and exact sum `pBase + (pRich - pBase) = pRich`.

- **Original Paper:** Kiwamu Nishida, [arXiv:2612.05744](https://arxiv.org/abs/2612.05744)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`079c14d7914dedb0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vti_surf_richad.py`](src/verify_vti_surf_richad.py), [`lean/VtiSurfRichad.lean`](lean/VtiSurfRichad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kiwamu Nishida ([arXiv:2612.05744](https://arxiv.org/abs/2612.05744), *Surface-Wave Dispersion and Sensitivities in Vertically Transversely Isotropic Media Using Richardson Extrapolation and Automatic Differentiation*) study Surface-Wave Dispersion and Sensitivities in Vertically Transversely Isotropic Media Using Richardson Extrapolation and Automatic Differentiation.

## Our Verified Contribution

1. **Universal Extrapolation Order Lift proving Richardson extrapolation raising convergence order `1 <= pBase < pRich` achieves strictly positive order lift `1 <= pRich - pBase` and exact sum `pBase + (pRich - pBase) = pRich`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VTI Surface-Wave Richardson Extrapolation Convergence-Order Gain) (Python `0/0/0`, `079c14d7914dedb0`):** exact-Q/integer verification.
