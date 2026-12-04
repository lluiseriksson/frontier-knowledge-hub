# DELTA: Dual-Delay Early-and-Late Tap Allocation for Pipelined LMS Adaptive Filters: Constructive Lean 4 Universal dual-delay tap-partition identity proving partitioning an `nTot`-tap adaptive filter into early (`nEarly`) and late (`nLate`) pipelined banks (`nEarly + nLate = nTot`) uniquely determines `nLate = nTot - nEarly`

- **Original Paper:** Mohd Tasleem Khan, [arXiv:2612.00490](https://arxiv.org/abs/2612.00490)
- **Date (UTC):** 2026-12-04T07:17:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7693a0e32bf07bb9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_delta_pipe_lms.py`](src/verify_delta_pipe_lms.py), [`lean/DeltaPipeLms.lean`](lean/DeltaPipeLms.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohd Tasleem Khan ([arXiv:2612.00490](https://arxiv.org/abs/2612.00490), *DELTA: Dual-Delay Early-and-Late Tap Allocation for Pipelined LMS Adaptive Filters*) study DELTA: Dual-Delay Early-and-Late Tap Allocation for Pipelined LMS Adaptive Filters.

## Our Verified Contribution

1. **Universal dual-delay tap-partition identity proving partitioning an `nTot`-tap adaptive filter into early (`nEarly`) and late (`nLate`) pipelined banks (`nEarly + nLate = nTot`) uniquely determines `nLate = nTot - nEarly` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DELTA Pipelined-LMS Dual-Delay Early-and-Late Tap Conservation) (Python `0/0/0`, `7693a0e32bf07bb9`):** exact-Q/integer verification.
