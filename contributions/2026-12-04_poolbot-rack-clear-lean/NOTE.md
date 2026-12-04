# PoolBot: A Humanoid Robot for Playing Complete Racks of Pool: Constructive Lean 4 Universal rack-clearing progress proving pocketing `1 <= k <= r` remaining object balls strictly decreases remaining table balls while conserving total rack size (`r - k < r` and `(r - k) + k = r`)

- **Original Paper:** Haotian Meng, Ting Huang, Mingju Gao, Hao Tang, [arXiv:2612.01696](https://arxiv.org/abs/2612.01696)
- **Date (UTC):** 2026-12-04T09:44:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`323adc2b710cab51`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_poolbot_rack_clear.py`](src/verify_poolbot_rack_clear.py), [`lean/PoolbotRackClear.lean`](lean/PoolbotRackClear.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haotian Meng, Ting Huang, Mingju Gao, Hao Tang ([arXiv:2612.01696](https://arxiv.org/abs/2612.01696), *PoolBot: A Humanoid Robot for Playing Complete Racks of Pool*) study PoolBot: A Humanoid Robot for Playing Complete Racks of Pool.

## Our Verified Contribution

1. **Universal rack-clearing progress proving pocketing `1 <= k <= r` remaining object balls strictly decreases remaining table balls while conserving total rack size (`r - k < r` and `(r - k) + k = r`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PoolBot Complete-Rack Ball-Clearing Conservation) (Python `0/0/0`, `323adc2b710cab51`):** exact-Q/integer verification.
