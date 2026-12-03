# Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug: Constructive Lean 4 Universal CI-soundness separation theorem (`warnClear, bugFree : Bool`)

- **Original Paper:** Xiaobo Chen, Yan Mo, Sihong He, [arXiv:2612.02421](https://arxiv.org/abs/2612.02421)
- **Date (UTC):** 2026-12-03T22:41:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a253cf07e6bd469`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_greenci_swallow.py`](src/verify_greenci_swallow.py), [`lean/GreenciSwallow.lean`](lean/GreenciSwallow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaobo Chen, Yan Mo, Sihong He ([arXiv:2612.02421](https://arxiv.org/abs/2612.02421), *Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug*) study Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug.

## Our Verified Contribution

1. **Universal CI-soundness separation theorem (`warnClear, bugFree : Bool`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`Green CI, Swallowed Errors`: Static-Warning vs Runtime-Bug Soundness Gap) (Python `0/0/0`, `6a253cf07e6bd469`):** exact-Q/integer verification.
