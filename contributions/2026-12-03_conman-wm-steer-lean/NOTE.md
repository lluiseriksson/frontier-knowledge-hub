# CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation: Constructive Lean 4 Universal action-flip threshold proving an adversarially boosted world-model evaluator score `sAdv = sClean + delta` strictly overtakes the clean action (`sClean < sAdv`) IFF manipulation boost `delta` is strictly positive (`1 <= delta`)

- **Original Paper:** Haoyu He, Fengqing Jiang, Radha Poovendran, Zhen Xiang, [arXiv:2612.03051](https://arxiv.org/abs/2612.03051)
- **Date (UTC):** 2026-12-04T04:51:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2318b7da28da841`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_conman_wm_steer.py`](src/verify_conman_wm_steer.py), [`lean/ConmanWmSteer.lean`](lean/ConmanWmSteer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyu He, Fengqing Jiang, Radha Poovendran, Zhen Xiang ([arXiv:2612.03051](https://arxiv.org/abs/2612.03051), *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*) study CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation.

## Our Verified Contribution

1. **Universal action-flip threshold proving an adversarially boosted world-model evaluator score `sAdv = sClean + delta` strictly overtakes the clean action (`sClean < sAdv`) IFF manipulation boost `delta` is strictly positive (`1 <= delta`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CONMAN Contrastive World-Model Steering Score-Inversion Threshold) (Python `0/0/0`, `f2318b7da28da841`):** exact-Q/integer verification.
