# Quantum Debugging in Action: Statistical and State Vector Assertions: Constructive Lean 4 Universal Bernoulli Shot-Variance Ceiling (4*p*(D-p) <= D^2) Certifying Chebyshev Shot Complexity

- **Original Paper:** Coco Gong, Rena Feng, Era Thaqi, Margaret Martonosi, [arXiv:2612.02079](https://arxiv.org/abs/2612.02079)
- **Date (UTC):** 2026-12-03T21:00:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`317ee75f77209e0a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qdebug_assertions.py`](src/verify_qdebug_assertions.py), [`lean/QdebugAssertions.lean`](lean/QdebugAssertions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Coco Gong, Rena Feng, Era Thaqi, Margaret Martonosi ([arXiv:2612.02079](https://arxiv.org/abs/2612.02079), *Quantum Debugging in Action: Statistical and State Vector Assertions*) implement statistical and state-vector debugging assertions for quantum programs in CUDA-Q without collapsing target workflows.

## Our Verified Contribution

1. **Universal Bernoulli Shot-Variance Ceiling (4*p*(D-p) <= D^2) Certifying Chebyshev Shot Complexity (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Bernoulli Variance Ceiling & 500-Shot Chebyshev Audit (Python `0/0/0`, `317ee75f77209e0a`):** exact-Q/integer verification.
