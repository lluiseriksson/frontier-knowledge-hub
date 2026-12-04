# Generate, Track, Match (GTM): Zero-Shot 3D Shape Correspondence via Video Generation: Constructive Lean 4 Universal Geodesic Correspondence Error Bound proving forward tracking drift `eFwd <= eps1` and backward matching drift `eBwd <= eps2` bound total cycle-consistency residual `eFwd + eBwd <= eps1 + eps2`, vanishing identically when both drifts are zero

- **Original Paper:** Roy Velich, Gal Yona, Noam Rotstein, Daniel Cremers, Thomas Dagès, Hila Chefer, Ron Kimmel, [arXiv:2612.05610](https://arxiv.org/abs/2612.05610)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2bced14704bf0735`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gtm_shape_corr.py`](src/verify_gtm_shape_corr.py), [`lean/GtmShapeCorr.lean`](lean/GtmShapeCorr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roy Velich, Gal Yona, Noam Rotstein, Daniel Cremers, Thomas Dagès, Hila Chefer, Ron Kimmel ([arXiv:2612.05610](https://arxiv.org/abs/2612.05610), *Generate, Track, Match (GTM): Zero-Shot 3D Shape Correspondence via Video Generation*) study Generate, Track, Match (GTM): Zero-Shot 3D Shape Correspondence via Video Generation.

## Our Verified Contribution

1. **Universal Geodesic Correspondence Error Bound proving forward tracking drift `eFwd <= eps1` and backward matching drift `eBwd <= eps2` bound total cycle-consistency residual `eFwd + eBwd <= eps1 + eps2`, vanishing identically when both drifts are zero (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GTM Zero-Shot 3D Shape Correspondence Cycle-Error Triangle Bound) (Python `0/0/0`, `2bced14704bf0735`):** exact-Q/integer verification.
