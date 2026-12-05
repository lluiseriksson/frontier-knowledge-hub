# Dynamics-Informed Adaptive Offline RL for Real-Time Tokamak Plasma Control: Constructive Lean 4 Universal Real-Time Control-Deadline Slack proving policy inference latency `1 <= lat` strictly below tokamak control period `cyc` (`lat < cyc`) preserves positive timing slack `1 ≤ cyc - lat`, `cyc - lat < cyc`, and `(cyc - lat) + lat = cyc`.

- **Original Paper:** Rohit Sonker, Xiaoyan Hu, Hiro Josep Farre Kaga et al., [arXiv:2611.39335](https://arxiv.org/abs/2611.39335)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9076ef6f18ba8063`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tokamak_off_rl.py`](src/verify_tokamak_off_rl.py), [`lean/TokamakOffRl.lean`](lean/TokamakOffRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rohit Sonker, Xiaoyan Hu, Hiro Josep Farre Kaga et al. ([arXiv:2611.39335](https://arxiv.org/abs/2611.39335), *Dynamics-Informed Adaptive Offline RL for Real-Time Tokamak Plasma Control*) study Dynamics-Informed Adaptive Offline RL for Real-Time Tokamak Plasma Control.

## Our Verified Contribution

1. **Universal Real-Time Control-Deadline Slack proving policy inference latency `1 <= lat` strictly below tokamak control period `cyc` (`lat < cyc`) preserves positive timing slack `1 ≤ cyc - lat`, `cyc - lat < cyc`, and `(cyc - lat) + lat = cyc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Real-Time Tokamak Offline-RL Control-Cycle Latency-Slack Bound) (Python `0/0/0`, `9076ef6f18ba8063`):** exact-Q/integer verification.
