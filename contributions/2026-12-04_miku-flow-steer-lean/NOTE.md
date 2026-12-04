# MIKU: Training-Free Adaptation of Vision-Language-Action Models via Retrieval-Augmented Flow Steering: Constructive Lean 4 Universal Convex Flow-Steering Monotonicity proving steering weight `alpha <= den` with `vBase <= vRet` preserves `den * vBase <= (den - alpha) * vBase + alpha * vRet`

- **Original Paper:** Kaneyoshi Hiratsuka, Satoshi Yamamori, Jun Morimoto, [arXiv:2612.00519](https://arxiv.org/abs/2612.00519)
- **Date (UTC):** 2026-12-04T12:06:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c9e9ac8081477bf0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_miku_flow_steer.py`](src/verify_miku_flow_steer.py), [`lean/MikuFlowSteer.lean`](lean/MikuFlowSteer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaneyoshi Hiratsuka, Satoshi Yamamori, Jun Morimoto ([arXiv:2612.00519](https://arxiv.org/abs/2612.00519), *MIKU: Training-Free Adaptation of Vision-Language-Action Models via Retrieval-Augmented Flow Steering*) study MIKU: Training-Free Adaptation of Vision-Language-Action Models via Retrieval-Augmented Flow Steering.

## Our Verified Contribution

1. **Universal Convex Flow-Steering Monotonicity proving steering weight `alpha <= den` with `vBase <= vRet` preserves `den * vBase <= (den - alpha) * vBase + alpha * vRet` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MIKU Retrieval-Augmented Flow-Steering Convex Monotonicity) (Python `0/0/0`, `c9e9ac8081477bf0`):** exact-Q/integer verification.
