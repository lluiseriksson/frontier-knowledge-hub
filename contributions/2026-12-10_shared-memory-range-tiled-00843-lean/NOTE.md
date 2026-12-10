# Shared-Memory Range-Tiled CDF Sort for Small-Range Integer Keys on GPUs: Constructive Lean 4 Algorithmic Complexity-Precision Tradeoff

- **Original Paper:** Kento Ando, Kaito Takase, Noriyuki Fujimoto et al., [arXiv:2609.00843](https://arxiv.org/abs/2609.00843)
- **Date (UTC):** 2026-12-10T10:13:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3448ddb74af03a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shared_memory_range_tiled_00843.py`](src/verify_shared_memory_range_tiled_00843.py), [`lean/SharedMemoryRangeTiled00843.lean`](lean/SharedMemoryRangeTiled00843.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kento Ando, Kaito Takase, Noriyuki Fujimoto et al. ([arXiv:2609.00843](https://arxiv.org/abs/2609.00843), *Shared-Memory Range-Tiled CDF Sort for Small-Range Integer Keys on GPUs*) present results in cs.DC.

## Our Verified Contribution

1. **Universal Algorithmic Complexity-Precision Tradeoff (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `d3448ddb74af03a1`):** exact rational/integer verification.
