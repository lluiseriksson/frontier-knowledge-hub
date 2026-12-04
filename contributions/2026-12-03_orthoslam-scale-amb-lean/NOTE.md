# OrthoSLAM: Aerial Localization and Mapping without a Surface Model: Constructive Lean 4 Universal pinhole scale-invariance identity proving simultaneous scaling of altitude `h` and ground span `g` by `k` preserves image projection identically (`(f*(k*g))*h = (f*g)*(k*h)`)

- **Original Paper:** Oussema Dhaouadi, Dominik Muhle, Nick Alexander Hübner, Markus Gross, Daniel Cremers, [arXiv:2612.04261](https://arxiv.org/abs/2612.04261)
- **Date (UTC):** 2026-12-04T02:34:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`974d07117dbeab7a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_orthoslam_scale_amb.py`](src/verify_orthoslam_scale_amb.py), [`lean/OrthoslamScaleAmb.lean`](lean/OrthoslamScaleAmb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oussema Dhaouadi, Dominik Muhle, Nick Alexander Hübner, Markus Gross, Daniel Cremers ([arXiv:2612.04261](https://arxiv.org/abs/2612.04261), *OrthoSLAM: Aerial Localization and Mapping without a Surface Model*) study OrthoSLAM: Aerial Localization and Mapping without a Surface Model.

## Our Verified Contribution

1. **Universal pinhole scale-invariance identity proving simultaneous scaling of altitude `h` and ground span `g` by `k` preserves image projection identically (`(f*(k*g))*h = (f*g)*(k*h)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (OrthoSLAM Aerial Pinhole Projection Exact Scale-Ambiguity Invariance) (Python `0/0/0`, `974d07117dbeab7a`):** exact-Q/integer verification.
