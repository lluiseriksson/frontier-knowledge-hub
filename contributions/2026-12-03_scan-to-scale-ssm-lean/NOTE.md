# From Scan to Scale: Rethinking State-Space Models for Vision: Constructive Lean 4 Universal 2D multi-scale reduction identity proving coarsening a `(2 * h) x (2 * w)` token grid by 2x along both spatial axes removes exact `3 * (h * w)` spatial tokens (`(2 * h) * (2 * w) - h * w = 3 * (h * w)`)

- **Original Paper:** Yejun Jung, Dongyun Kim, Sungjoon Choi, [arXiv:2612.03931](https://arxiv.org/abs/2612.03931)
- **Date (UTC):** 2026-12-04T04:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b2fa07dd95ffe31a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scan_to_scale_ssm.py`](src/verify_scan_to_scale_ssm.py), [`lean/ScanToScaleSsm.lean`](lean/ScanToScaleSsm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yejun Jung, Dongyun Kim, Sungjoon Choi ([arXiv:2612.03931](https://arxiv.org/abs/2612.03931), *From Scan to Scale: Rethinking State-Space Models for Vision*) study From Scan to Scale: Rethinking State-Space Models for Vision.

## Our Verified Contribution

1. **Universal 2D multi-scale reduction identity proving coarsening a `(2 * h) x (2 * w)` token grid by 2x along both spatial axes removes exact `3 * (h * w)` spatial tokens (`(2 * h) * (2 * w) - h * w = 3 * (h * w)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Scan-to-Scale Vision Multi-Scale 2x2 Spatial Pyramid Reduction Identity) (Python `0/0/0`, `b2fa07dd95ffe31a`):** exact-Q/integer verification.
