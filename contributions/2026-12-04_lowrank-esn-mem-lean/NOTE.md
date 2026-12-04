# Rank as a memory dial: structure and limits of low-rank echo state networks: Constructive Lean 4 Universal Low-Rank Reservoir Compression Bound proving that for an `N`-unit reservoir factored at rank `r` with `2 * r <= N`, factored parameter count `2 * r * N` is strictly bounded by dense reservoir weights `N * N`, and tightening rank `r' <= r` monotonically reduces `2 * r' * N <= 2 * r * N`

- **Original Paper:** Jongha Jeon, Jinhyung Kim, [arXiv:2612.05144](https://arxiv.org/abs/2612.05144)
- **Date (UTC):** 2026-12-04T19:00:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6c2bceef3c30d9d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lowrank_esn_mem.py`](src/verify_lowrank_esn_mem.py), [`lean/LowrankEsnMem.lean`](lean/LowrankEsnMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jongha Jeon, Jinhyung Kim ([arXiv:2612.05144](https://arxiv.org/abs/2612.05144), *Rank as a memory dial: structure and limits of low-rank echo state networks*) study Rank as a memory dial: structure and limits of low-rank echo state networks.

## Our Verified Contribution

1. **Universal Low-Rank Reservoir Compression Bound proving that for an `N`-unit reservoir factored at rank `r` with `2 * r <= N`, factored parameter count `2 * r * N` is strictly bounded by dense reservoir weights `N * N`, and tightening rank `r' <= r` monotonically reduces `2 * r' * N <= 2 * r * N` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Rank Echo State Network Rank-Bounded Memory-Capacity & Parameter Savings) (Python `0/0/0`, `6c2bceef3c30d9d0`):** exact-Q/integer verification.
