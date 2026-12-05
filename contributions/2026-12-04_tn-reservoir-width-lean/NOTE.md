# Low-entanglement tensor-network reservoir computing with memory provided by width: Constructive Lean 4 Universal Reservoir Width-Capacity Scaling proving widening a depth-`d` (`1 <= d`) low-entanglement reservoir from `w1` to `w2 > w1` strictly increases state-memory capacity `d * w1 < d * w2` by exact `d * (w2 - w1)`

- **Original Paper:** Ryo Sakai, Kohei Suzuki, [arXiv:2612.06309](https://arxiv.org/abs/2612.06309)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1895969411172a76`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tn_reservoir_width.py`](src/verify_tn_reservoir_width.py), [`lean/TnReservoirWidth.lean`](lean/TnReservoirWidth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryo Sakai, Kohei Suzuki ([arXiv:2612.06309](https://arxiv.org/abs/2612.06309), *Low-entanglement tensor-network reservoir computing with memory provided by width*) study Low-entanglement tensor-network reservoir computing with memory provided by width.

## Our Verified Contribution

1. **Universal Reservoir Width-Capacity Scaling proving widening a depth-`d` (`1 <= d`) low-entanglement reservoir from `w1` to `w2 > w1` strictly increases state-memory capacity `d * w1 < d * w2` by exact `d * (w2 - w1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Entanglement Tensor-Network Reservoir Width-Memory Scaling) (Python `0/0/0`, `1895969411172a76`):** exact-Q/integer verification.
