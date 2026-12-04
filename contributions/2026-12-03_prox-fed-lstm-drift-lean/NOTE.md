# An Adaptive Proximal Federated LSTM Framework for Intrusion Detection in IoT Wireless Sensor Networks: Constructive Lean 4 Universal proximal-objective lower bound proving that for nonnegative proximal weight `mu >= 0`, `loss + mu * (w - wg)^2 >= loss`, with exact penalty vanishing when `w = wg`

- **Original Paper:** Nguyen Thi My Binh, Dam Khac Quang Anh, Vu Xuan Hung, Hoang Tan Minh, Le Anh Dung, Nguyen Nhu Son, [arXiv:2612.03245](https://arxiv.org/abs/2612.03245)
- **Date (UTC):** 2026-12-04T02:34:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`12ab608e9cb9f14f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prox_fed_lstm_drift.py`](src/verify_prox_fed_lstm_drift.py), [`lean/ProxFedLstmDrift.lean`](lean/ProxFedLstmDrift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nguyen Thi My Binh, Dam Khac Quang Anh, Vu Xuan Hung, Hoang Tan Minh, Le Anh Dung, Nguyen Nhu Son ([arXiv:2612.03245](https://arxiv.org/abs/2612.03245), *An Adaptive Proximal Federated LSTM Framework for Intrusion Detection in IoT Wireless Sensor Networks*) study An Adaptive Proximal Federated LSTM Framework for Intrusion Detection in IoT Wireless Sensor Networks.

## Our Verified Contribution

1. **Universal proximal-objective lower bound proving that for nonnegative proximal weight `mu >= 0`, `loss + mu * (w - wg)^2 >= loss`, with exact penalty vanishing when `w = wg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive Proximal Federated LSTM Client-Drift Penalty Nonnegativity) (Python `0/0/0`, `12ab608e9cb9f14f`):** exact-Q/integer verification.
