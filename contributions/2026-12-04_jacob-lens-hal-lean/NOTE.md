# When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs: Constructive Lean 4 Universal Patch-Jacobian Separability Bound proving positive grounded-vs-hallucinated sensitivity gap `margin >= 1` with `jHal + margin = jReal` guarantees `jHal < jReal`

- **Original Paper:** Davide Bucciarelli, Chongzhe Zhang, Driton Salihu, Marcella Cornia, Lorenzo Baraldi, Feng Liu, [arXiv:2612.04517](https://arxiv.org/abs/2612.04517)
- **Date (UTC):** 2026-12-04T18:58:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87ad6df86959e4e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jacob_lens_hal.py`](src/verify_jacob_lens_hal.py), [`lean/JacobLensHal.lean`](lean/JacobLensHal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Davide Bucciarelli, Chongzhe Zhang, Driton Salihu, Marcella Cornia, Lorenzo Baraldi, Feng Liu ([arXiv:2612.04517](https://arxiv.org/abs/2612.04517), *When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs*) study When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs.

## Our Verified Contribution

1. **Universal Patch-Jacobian Separability Bound proving positive grounded-vs-hallucinated sensitivity gap `margin >= 1` with `jHal + margin = jReal` guarantees `jHal < jReal` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Jacobian Lenses Multimodal Hallucination Sensitivity-Margin Bound) (Python `0/0/0`, `87ad6df86959e4e9`):** exact-Q/integer verification.
