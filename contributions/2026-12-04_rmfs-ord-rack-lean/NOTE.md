# A Two-Stage LLM-Driven Generalized Framework for Joint Order-Rack Optimization in RMFS: Constructive Lean 4 Universal Rack-Consolidation Trip Savings proving batching `k >= 2` customer orders per rack presentation across `q >= 1` trips fulfills `q * k` orders while strictly saving `q * (k - 1)` robot trips (`q < q * k`)

- **Original Paper:** Hao Chen, Jiayuan Li, Jiyu Yao, Xiang Shi, Fang Deng, [arXiv:2612.06025](https://arxiv.org/abs/2612.06025)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac9dec237158a4b5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rmfs_ord_rack.py`](src/verify_rmfs_ord_rack.py), [`lean/RmfsOrdRack.lean`](lean/RmfsOrdRack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Chen, Jiayuan Li, Jiyu Yao, Xiang Shi, Fang Deng ([arXiv:2612.06025](https://arxiv.org/abs/2612.06025), *A Two-Stage LLM-Driven Generalized Framework for Joint Order-Rack Optimization in RMFS*) study A Two-Stage LLM-Driven Generalized Framework for Joint Order-Rack Optimization in RMFS.

## Our Verified Contribution

1. **Universal Rack-Consolidation Trip Savings proving batching `k >= 2` customer orders per rack presentation across `q >= 1` trips fulfills `q * k` orders while strictly saving `q * (k - 1)` robot trips (`q < q * k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RMFS Joint Order-Rack Consolidation Robot-Trip Reduction) (Python `0/0/0`, `ac9dec237158a4b5`):** exact-Q/integer verification.
