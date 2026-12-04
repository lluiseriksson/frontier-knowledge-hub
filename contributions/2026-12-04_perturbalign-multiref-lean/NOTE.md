# PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs: Constructive Lean 4 Universal multi-reference convex bound proving any non-negative weighted sum of two reference perturbation profiles bounded above by `u` (`r1 <= u`, `r2 <= u`) stays bounded by `(w1 + w2) * u` (`w1 * r1 + w2 * r2 <= (w1 + w2) * u`)

- **Original Paper:** Jie Deng, Dan Liu, Libo Zhang, [arXiv:2612.01864](https://arxiv.org/abs/2612.01864)
- **Date (UTC):** 2026-12-04T09:44:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cfd35fe5a6bec605`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perturbalign_multiref.py`](src/verify_perturbalign_multiref.py), [`lean/PerturbalignMultiref.lean`](lean/PerturbalignMultiref.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Deng, Dan Liu, Libo Zhang ([arXiv:2612.01864](https://arxiv.org/abs/2612.01864), *PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs*) study PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs.

## Our Verified Contribution

1. **Universal multi-reference convex bound proving any non-negative weighted sum of two reference perturbation profiles bounded above by `u` (`r1 <= u`, `r2 <= u`) stays bounded by `(w1 + w2) * u` (`w1 * r1 + w2 * r2 <= (w1 + w2) * u`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PerturbAlign Multi-Reference Cell-Perturbation Convex Envelope) (Python `0/0/0`, `cfd35fe5a6bec605`):** exact-Q/integer verification.
