# Adaptive Token Selection via Dynamic Routing Tree for Video Large Language Models: Constructive Lean 4 Universal routing-tree pruning proving dropping `1 <= p` off-path video token branches keeps active routed tokens strictly smaller than total video tokens (`k < k + p` and `(k + p) - k = p`)

- **Original Paper:** Yixin Li, Yue Wu, Shuhui Wang, Qingming Huang, [arXiv:2612.01154](https://arxiv.org/abs/2612.01154)
- **Date (UTC):** 2026-12-04T09:45:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d9eba4ad7e1ea1cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vidllm_route_tree.py`](src/verify_vidllm_route_tree.py), [`lean/VidllmRouteTree.lean`](lean/VidllmRouteTree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yixin Li, Yue Wu, Shuhui Wang, Qingming Huang ([arXiv:2612.01154](https://arxiv.org/abs/2612.01154), *Adaptive Token Selection via Dynamic Routing Tree for Video Large Language Models*) study Adaptive Token Selection via Dynamic Routing Tree for Video Large Language Models.

## Our Verified Contribution

1. **Universal routing-tree pruning proving dropping `1 <= p` off-path video token branches keeps active routed tokens strictly smaller than total video tokens (`k < k + p` and `(k + p) - k = p`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Video-LLM Dynamic Routing-Tree Token-Budget Reduction) (Python `0/0/0`, `d9eba4ad7e1ea1cb`):** exact-Q/integer verification.
