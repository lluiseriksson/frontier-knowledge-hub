# A Framing Problem: How Reliably Can Vision-Language Models Describe Cinematic Shot Size?: Constructive Lean 4 Universal Ordinal Shot-Scale Error Symmetry proving absolute shot-scale error `(sPred - sTrue).natAbs` is symmetric under over- vs under-framing (`(sPred - sTrue).natAbs = (sTrue - sPred).natAbs`)

- **Original Paper:** David Ledo, Frederik Brudy, [arXiv:2612.00116](https://arxiv.org/abs/2612.00116)
- **Date (UTC):** 2026-12-04T12:06:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c0e5622e89a16764`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlm_shot_framing.py`](src/verify_vlm_shot_framing.py), [`lean/VlmShotFraming.lean`](lean/VlmShotFraming.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Ledo, Frederik Brudy ([arXiv:2612.00116](https://arxiv.org/abs/2612.00116), *A Framing Problem: How Reliably Can Vision-Language Models Describe Cinematic Shot Size?*) study A Framing Problem: How Reliably Can Vision-Language Models Describe Cinematic Shot Size?.

## Our Verified Contribution

1. **Universal Ordinal Shot-Scale Error Symmetry proving absolute shot-scale error `(sPred - sTrue).natAbs` is symmetric under over- vs under-framing (`(sPred - sTrue).natAbs = (sTrue - sPred).natAbs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLM Cinematic Shot-Size Ordinal Framing Error Symmetry) (Python `0/0/0`, `c0e5622e89a16764`):** exact-Q/integer verification.
