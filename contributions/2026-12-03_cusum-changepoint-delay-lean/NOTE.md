# Active Sampling for Change-Point Detection: Constructive Lean 4 Universal Page CUSUM Nonnegativity/Monotonicity, Universal Inductive Post-Change Linear Drift Bound W_k >= k*delta & Zero-Axiom [] Threshold-Crossing Kernel

- **Original Paper:** Charles R. Doss, Qiuyun Zhu, [arXiv:2612.02773](https://arxiv.org/abs/2612.02773)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`938d197a290e365a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cusum_changepoint_delay.py`](src/verify_cusum_changepoint_delay.py), [`lean/CUSUMChangepointDelay.lean`](lean/CUSUMChangepointDelay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charles R. Doss and Qiuyun Zhu ([arXiv:2612.02773](https://arxiv.org/abs/2612.02773), *Active sampling for change-point detection*) analyze quickest multi-stream change-point detection procedures under active-sampling budget constraints.

## Our Verified Contribution

1. **Universal Page CUSUM Step Non-Negativity & Monotonicity (`0 <= W'`, `W + z <= W'`), Universal Inductive Post-Change Linear Drift Lower Bound `k * delta <= W_k` (Certifying Finite Detection Delay `<= ceil(h / delta)`) & Zero-Axiom `[]` Threshold-Crossing & Pre-Change Zero-Pinning Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact CUSUM drift accumulation.
2. **8-Step Pre/Post-Change CUSUM Trajectory & Exact Max-Suffix Identity `W_n = max_{k <= n} sum_{j=k+1}^n z_j` Audit (Python `0/0/0`):** certifies exact sequential change-point detection bounds.
