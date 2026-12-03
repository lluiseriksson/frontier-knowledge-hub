# Quantum masking channels with qubit outputs: Exact optima and sharp approximation guarantees: Constructive Lean 4 Universal Complementary-Channel Minimax Leakage Lower Bound & Strict Suboptimality of Asymmetric Masking

- **Original Paper:** Chen-Ming Bai, Yu Luo, [arXiv:2612.03461](https://arxiv.org/abs/2612.03461)
- **Date (UTC):** 2026-12-03T21:00:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1763872f01e2cbaa`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_qmask_qubit_opt.py`](src/verify_qmask_qubit_opt.py), [`lean/QmaskQubitOpt.lean`](lean/QmaskQubitOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chen-Ming Bai, Yu Luo ([arXiv:2612.03461](https://arxiv.org/abs/2612.03461), *Quantum masking channels with qubit outputs: Exact optima and sharp approximation guarantees*) determine exact minimax diamond-distance leakage bounds for bipartite quantum channel masking with qubit shares.

## Our Verified Contribution

1. **Universal Complementary-Channel Minimax Leakage Lower Bound & Strict Suboptimality of Asymmetric Masking (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Simultaneous Complementary Leakage Trade-Off Audit (Python `0/0/0`, `1763872f01e2cbaa`):** exact-Q/integer verification.
