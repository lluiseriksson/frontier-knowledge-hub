# Sweep #3448 — Augmenting LSTM performance on financial time series forecasting via architecture search: Constructive Lean 4 Universal NAS-selection dominance proving choosing the lower validation-error LSTM cell (`min lBase lNas`) achieves forecasting loss no worse than either baseline or candidate (`min lBase lNas <= lBase /\ min lBase lNas <= lNas`) (`arXiv:2612.01811`)

- **Date (UTC):** 2026-12-04T07:17:03Z
- **Original author(s):** Gianluca Peri, Francesco D'Angelo, Andrea Nocentini, Pier Paolo Panti, Duccio Fanelli ([arXiv:2612.01811](https://arxiv.org/abs/2612.01811))
- **Contribution:** `contributions/2026-12-03_lstm-fin-nas-lean` (#3347)
- **Verification:** Python `0/0/0` (`aeb079c86d21cbad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal NAS-selection dominance proving choosing the lower validation-error LSTM cell (`min lBase lNas`) achieves forecasting loss no worse than either baseline or candidate (`min lBase lNas <= lBase /\ min lBase lNas <= lNas`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Financial-Time-Series LSTM Architecture-Search Minimax Error Dominance) (`0/0/0`):** exact arithmetic audit (`aeb079c86d21cbad`).
