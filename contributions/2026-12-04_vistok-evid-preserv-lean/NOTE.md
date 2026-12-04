# Beyond Accuracy: Evaluating Evidence Preservation under Visual Token Pruning in MLLMs: Constructive Lean 4 Universal evidence-retention headroom proving whenever kept tokens `k` preserve all `e` task-critical evidence tokens (`e <= k`) while strictly pruning the raw visual budget (`k < N`), pruned savings `N - k` are strictly positive and `e < N`

- **Original Paper:** Kahyeon Kim, Byeonggeuk Lim, YoungBin Kim, [arXiv:2612.01178](https://arxiv.org/abs/2612.01178)
- **Date (UTC):** 2026-12-04T09:45:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b5b350843e5f410`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vistok_evid_preserv.py`](src/verify_vistok_evid_preserv.py), [`lean/VistokEvidPreserv.lean`](lean/VistokEvidPreserv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kahyeon Kim, Byeonggeuk Lim, YoungBin Kim ([arXiv:2612.01178](https://arxiv.org/abs/2612.01178), *Beyond Accuracy: Evaluating Evidence Preservation under Visual Token Pruning in MLLMs*) study Beyond Accuracy: Evaluating Evidence Preservation under Visual Token Pruning in MLLMs.

## Our Verified Contribution

1. **Universal evidence-retention headroom proving whenever kept tokens `k` preserve all `e` task-critical evidence tokens (`e <= k`) while strictly pruning the raw visual budget (`k < N`), pruned savings `N - k` are strictly positive and `e < N` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MLLM Visual-Token Pruning Evidence-Preservation Headroom) (Python `0/0/0`, `2b5b350843e5f410`):** exact-Q/integer verification.
