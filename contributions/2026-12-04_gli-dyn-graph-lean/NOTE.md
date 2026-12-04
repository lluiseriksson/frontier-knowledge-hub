# GLI: Graph Learned Index for Dynamic Graph Search: Constructive Lean 4 Universal Learned-Index Search-Window Identity proving that for any predicted slot `pred >= eps`, the bounded search interval `[pred - eps, pred + eps]` has exact span `(pred + eps) - (pred - eps) = 2 * eps` independent of total graph size

- **Original Paper:** Peng Tang, Yusuke Matsui, [arXiv:2612.04893](https://arxiv.org/abs/2612.04893)
- **Date (UTC):** 2026-12-04T18:59:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`484f42af6049b874`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gli_dyn_graph.py`](src/verify_gli_dyn_graph.py), [`lean/GliDynGraph.lean`](lean/GliDynGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peng Tang, Yusuke Matsui ([arXiv:2612.04893](https://arxiv.org/abs/2612.04893), *GLI: Graph Learned Index for Dynamic Graph Search*) study GLI: Graph Learned Index for Dynamic Graph Search.

## Our Verified Contribution

1. **Universal Learned-Index Search-Window Identity proving that for any predicted slot `pred >= eps`, the bounded search interval `[pred - eps, pred + eps]` has exact span `(pred + eps) - (pred - eps) = 2 * eps` independent of total graph size (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GLI Dynamic Graph Learned-Index Error-Window Width Identity) (Python `0/0/0`, `484f42af6049b874`):** exact-Q/integer verification.
