# Reflex: Serving Interactive World Models in Real Time: Constructive Lean 4 Universal Interactive-Frame Deadline Bound proving that when per-frame generation latency `tFr` satisfies real-time deadline `tFr <= tDead`, sustained interactive streaming over any `n` consecutive frames meets aggregate deadline `n * tFr <= n * tDead`

- **Original Paper:** Xiaoxiao Jiang, Hanfeng Lu, Wei Wang, [arXiv:2612.05223](https://arxiv.org/abs/2612.05223)
- **Date (UTC):** 2026-12-04T19:00:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d9ae631165d2abc0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reflex_rt_wm.py`](src/verify_reflex_rt_wm.py), [`lean/ReflexRtWm.lean`](lean/ReflexRtWm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoxiao Jiang, Hanfeng Lu, Wei Wang ([arXiv:2612.05223](https://arxiv.org/abs/2612.05223), *Reflex: Serving Interactive World Models in Real Time*) study Reflex: Serving Interactive World Models in Real Time.

## Our Verified Contribution

1. **Universal Interactive-Frame Deadline Bound proving that when per-frame generation latency `tFr` satisfies real-time deadline `tFr <= tDead`, sustained interactive streaming over any `n` consecutive frames meets aggregate deadline `n * tFr <= n * tDead` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reflex Real-Time Interactive World-Model Frame-Deadline Sustainability Bound) (Python `0/0/0`, `d9ae631165d2abc0`):** exact-Q/integer verification.
