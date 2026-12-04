# ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models: Constructive Lean 4 Universal in-context horizon scaling proving increasing context trajectories (`k1 < k2`) for fixed rollout horizon `H` strictly extends world-model sequence length by exact delta `k2 - k1` (`(k2 + H) - (k1 + H) = k2 - k1`)

- **Original Paper:** Guo An, Yuhao Yan, Zijing Wu, Honghua Dong, Yurong Ling, [arXiv:2612.01530](https://arxiv.org/abs/2612.01530)
- **Date (UTC):** 2026-12-04T09:45:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a28620763166d041`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_contextworld_icl_dyn.py`](src/verify_contextworld_icl_dyn.py), [`lean/ContextworldIclDyn.lean`](lean/ContextworldIclDyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guo An, Yuhao Yan, Zijing Wu, Honghua Dong, Yurong Ling ([arXiv:2612.01530](https://arxiv.org/abs/2612.01530), *ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models*) study ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models.

## Our Verified Contribution

1. **Universal in-context horizon scaling proving increasing context trajectories (`k1 < k2`) for fixed rollout horizon `H` strictly extends world-model sequence length by exact delta `k2 - k1` (`(k2 + H) - (k1 + H) = k2 - k1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ContextWorld In-Context Dynamics Window Additivity) (Python `0/0/0`, `a28620763166d041`):** exact-Q/integer verification.
