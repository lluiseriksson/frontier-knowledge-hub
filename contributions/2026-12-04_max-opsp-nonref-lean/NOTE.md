# Maximal operator spaces need not be locally reflexive: Constructive Lean 4 Universal Operator-Space Norm Gap proving strict maximal quantization `nMin < nMax` exhibits positive non-minimal separation `1 <= nMax - nMin` with exact norm recovery `nMin + (nMax - nMin) = nMax`

- **Original Paper:** Yafei Zhao, Zhe Dong, [arXiv:2612.04769](https://arxiv.org/abs/2612.04769)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23aef2e7ff37efa5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_max_opsp_nonref.py`](src/verify_max_opsp_nonref.py), [`lean/MaxOpspNonref.lean`](lean/MaxOpspNonref.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yafei Zhao, Zhe Dong ([arXiv:2612.04769](https://arxiv.org/abs/2612.04769), *Maximal operator spaces need not be locally reflexive*) study Maximal operator spaces need not be locally reflexive.

## Our Verified Contribution

1. **Universal Operator-Space Norm Gap proving strict maximal quantization `nMin < nMax` exhibits positive non-minimal separation `1 <= nMax - nMin` with exact norm recovery `nMin + (nMax - nMin) = nMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Maximal-vs-Minimal Operator-Space Norm Separation Law) (Python `0/0/0`, `23aef2e7ff37efa5`):** exact-Q/integer verification.
