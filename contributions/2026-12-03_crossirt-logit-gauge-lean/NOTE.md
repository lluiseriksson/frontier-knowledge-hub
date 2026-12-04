# CrossIRT: From Fragmented Agent Leaderboards to Transferable Process Signals: Constructive Lean 4 Universal 2PL IRT logit shift-gauge invariance (`a * ((theta + c) - (b + c)) = a * (theta - b)`) and strict ability monotonicity (`theta1 < theta2 => a*(theta1 - b) < a*(theta2 - b)` for `0 < a`)

- **Original Paper:** Beiduo Chen, Muxi Chen, Chenchen Zhao, Cheng Yang, Hexuan Deng, Geyuan Zhu, [arXiv:2612.04148](https://arxiv.org/abs/2612.04148)
- **Date (UTC):** 2026-12-04T02:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b2ae37c9d7a449e5`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_crossirt_logit_gauge.py`](src/verify_crossirt_logit_gauge.py), [`lean/CrossirtLogitGauge.lean`](lean/CrossirtLogitGauge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Beiduo Chen, Muxi Chen, Chenchen Zhao, Cheng Yang, Hexuan Deng, Geyuan Zhu ([arXiv:2612.04148](https://arxiv.org/abs/2612.04148), *CrossIRT: From Fragmented Agent Leaderboards to Transferable Process Signals*) study CrossIRT: From Fragmented Agent Leaderboards to Transferable Process Signals.

## Our Verified Contribution

1. **Universal 2PL IRT logit shift-gauge invariance (`a * ((theta + c) - (b + c)) = a * (theta - b)`) and strict ability monotonicity (`theta1 < theta2 => a*(theta1 - b) < a*(theta2 - b)` for `0 < a`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CrossIRT Item Response Theory Logit Monotonicity and Gauge Invariance) (Python `0/0/0`, `b2ae37c9d7a449e5`):** exact-Q/integer verification.
