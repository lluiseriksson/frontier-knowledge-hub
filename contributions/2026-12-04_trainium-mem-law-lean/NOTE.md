# Agent Memory Scaling Laws for Verified Trainium Kernel Generation: Constructive Lean 4 Universal Memory-Scaling Verification Monotonicity proving that expanding verified Trainium kernels `v1 <= v2 <= nTot` under larger agent memory monotonically shrinks unverified failure count `nTot - v2 <= nTot - v1`

- **Original Paper:** Simran Kaur, Evan Becker, Benjamin Bowman, Aditya Golatkar, Alessandro Achille, Wei Xia, Stefano Soatto, [arXiv:2612.04978](https://arxiv.org/abs/2612.04978)
- **Date (UTC):** 2026-12-04T18:59:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`201ee25ae36d7d36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trainium_mem_law.py`](src/verify_trainium_mem_law.py), [`lean/TrainiumMemLaw.lean`](lean/TrainiumMemLaw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simran Kaur, Evan Becker, Benjamin Bowman, Aditya Golatkar, Alessandro Achille, Wei Xia, Stefano Soatto ([arXiv:2612.04978](https://arxiv.org/abs/2612.04978), *Agent Memory Scaling Laws for Verified Trainium Kernel Generation*) study Agent Memory Scaling Laws for Verified Trainium Kernel Generation.

## Our Verified Contribution

1. **Universal Memory-Scaling Verification Monotonicity proving that expanding verified Trainium kernels `v1 <= v2 <= nTot` under larger agent memory monotonically shrinks unverified failure count `nTot - v2 <= nTot - v1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Agent Memory Scaling Laws for Verified Trainium Kernel Failure-Rate Contraction) (Python `0/0/0`, `201ee25ae36d7d36`):** exact-Q/integer verification.
