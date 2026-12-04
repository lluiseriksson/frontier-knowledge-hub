# WADE: Wasserstein Distributional Alignment for Knowledge Erasure in LLMs: Constructive Lean 4 Universal Joint Forget-Retain Wasserstein Budget Bound proving individual bounds `wForget <= eps` and `wRetain <= eps` guarantee aggregate divergence `wForget + wRetain <= 2 * eps`

- **Original Paper:** Hanyu Pei, Shang Liu, Zeyan Liu, [arXiv:2612.00534](https://arxiv.org/abs/2612.00534)
- **Date (UTC):** 2026-12-04T12:06:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`51bee88386d378c6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wade_wass_erasure.py`](src/verify_wade_wass_erasure.py), [`lean/WadeWassErasure.lean`](lean/WadeWassErasure.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanyu Pei, Shang Liu, Zeyan Liu ([arXiv:2612.00534](https://arxiv.org/abs/2612.00534), *WADE: Wasserstein Distributional Alignment for Knowledge Erasure in LLMs*) study WADE: Wasserstein Distributional Alignment for Knowledge Erasure in LLMs.

## Our Verified Contribution

1. **Universal Joint Forget-Retain Wasserstein Budget Bound proving individual bounds `wForget <= eps` and `wRetain <= eps` guarantee aggregate divergence `wForget + wRetain <= 2 * eps` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WADE Wasserstein Distributional Alignment Knowledge Erasure) (Python `0/0/0`, `51bee88386d378c6`):** exact-Q/integer verification.
