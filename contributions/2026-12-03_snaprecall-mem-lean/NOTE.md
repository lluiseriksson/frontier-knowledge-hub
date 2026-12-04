# SnapRecall: Real-Time Video Understanding with Cumulative Memory Routing: Constructive Lean 4 Universal streaming-memory conservation proving whenever active plus routed cumulative memory respects cap `mAct + mCum <= B`, total allocation plus free headroom recovers exact `B`

- **Original Paper:** Minjoon Jung, Geonhwa Jeong, Lorenzo Torresani, [arXiv:2612.02857](https://arxiv.org/abs/2612.02857)
- **Date (UTC):** 2026-12-04T04:51:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9dfd21c048cefa3c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_snaprecall_mem.py`](src/verify_snaprecall_mem.py), [`lean/SnaprecallMem.lean`](lean/SnaprecallMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minjoon Jung, Geonhwa Jeong, Lorenzo Torresani ([arXiv:2612.02857](https://arxiv.org/abs/2612.02857), *SnapRecall: Real-Time Video Understanding with Cumulative Memory Routing*) study SnapRecall: Real-Time Video Understanding with Cumulative Memory Routing.

## Our Verified Contribution

1. **Universal streaming-memory conservation proving whenever active plus routed cumulative memory respects cap `mAct + mCum <= B`, total allocation plus free headroom recovers exact `B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SnapRecall Cumulative-Memory Routing Fixed-Budget Conservation) (Python `0/0/0`, `9dfd21c048cefa3c`):** exact-Q/integer verification.
