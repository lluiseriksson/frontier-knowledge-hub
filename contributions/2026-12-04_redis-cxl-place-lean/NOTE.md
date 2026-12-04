# Where Should Your Keys Live? Metadata-Aware Placement for Redis on CXL Memory: Constructive Lean 4 Universal Tiered-Memory Latency Sandwich proving that for DRAM hits `hDram` and CXL hits `hCxl` (`hDram + hCxl = hTot`) with `lDram <= lCxl`, total access latency satisfies `hTot * lDram <= hDram * lDram + hCxl * lCxl ∧ hDram * lDram + hCxl * lCxl <= hTot * lCxl`

- **Original Paper:** Duo Zhang, Younghoon Min, Jongryool Kim, [arXiv:2612.04788](https://arxiv.org/abs/2612.04788)
- **Date (UTC):** 2026-12-04T18:59:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db3464026175348f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_redis_cxl_place.py`](src/verify_redis_cxl_place.py), [`lean/RedisCxlPlace.lean`](lean/RedisCxlPlace.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Duo Zhang, Younghoon Min, Jongryool Kim ([arXiv:2612.04788](https://arxiv.org/abs/2612.04788), *Where Should Your Keys Live? Metadata-Aware Placement for Redis on CXL Memory*) study Where Should Your Keys Live? Metadata-Aware Placement for Redis on CXL Memory.

## Our Verified Contribution

1. **Universal Tiered-Memory Latency Sandwich proving that for DRAM hits `hDram` and CXL hits `hCxl` (`hDram + hCxl = hTot`) with `lDram <= lCxl`, total access latency satisfies `hTot * lDram <= hDram * lDram + hCxl * lCxl ∧ hDram * lDram + hCxl * lCxl <= hTot * lCxl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Redis on CXL Tiered DRAM-vs-CXL Weighted Latency Sandwich Bound) (Python `0/0/0`, `db3464026175348f`):** exact-Q/integer verification.
