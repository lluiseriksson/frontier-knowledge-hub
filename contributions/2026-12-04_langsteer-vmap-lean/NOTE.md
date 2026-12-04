# LangSteer: Inference-Time Steering of Generative Policies with Language-Derived Value Maps: Constructive Lean 4 Universal Inference-Time Steering Lift proving positive value-map steering gain `gain >= 1` with `sBase + gain = sSteer` enforces `sBase < sSteer`

- **Original Paper:** Michal Lewkowicz, Aryan Naveen, Nick Walker, Nicholas Roy, Andreea Bobu, [arXiv:2612.04646](https://arxiv.org/abs/2612.04646)
- **Date (UTC):** 2026-12-04T18:58:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`860e0829c4b500e0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_langsteer_vmap.py`](src/verify_langsteer_vmap.py), [`lean/LangsteerVmap.lean`](lean/LangsteerVmap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michal Lewkowicz, Aryan Naveen, Nick Walker, Nicholas Roy, Andreea Bobu ([arXiv:2612.04646](https://arxiv.org/abs/2612.04646), *LangSteer: Inference-Time Steering of Generative Policies with Language-Derived Value Maps*) study LangSteer: Inference-Time Steering of Generative Policies with Language-Derived Value Maps.

## Our Verified Contribution

1. **Universal Inference-Time Steering Lift proving positive value-map steering gain `gain >= 1` with `sBase + gain = sSteer` enforces `sBase < sSteer` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LangSteer Language-Value-Map Policy-Steering Gain Bound) (Python `0/0/0`, `860e0829c4b500e0`):** exact-Q/integer verification.
