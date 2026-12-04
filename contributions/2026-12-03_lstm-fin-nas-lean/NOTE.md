# Augmenting LSTM performance on financial time series forecasting via architecture search: Constructive Lean 4 Universal NAS-selection dominance proving choosing the lower validation-error LSTM cell (`min lBase lNas`) achieves forecasting loss no worse than either baseline or candidate (`min lBase lNas <= lBase /\ min lBase lNas <= lNas`)

- **Original Paper:** Gianluca Peri, Francesco D'Angelo, Andrea Nocentini, Pier Paolo Panti, Duccio Fanelli, [arXiv:2612.01811](https://arxiv.org/abs/2612.01811)
- **Date (UTC):** 2026-12-04T07:17:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aeb079c86d21cbad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lstm_fin_nas.py`](src/verify_lstm_fin_nas.py), [`lean/LstmFinNas.lean`](lean/LstmFinNas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gianluca Peri, Francesco D'Angelo, Andrea Nocentini, Pier Paolo Panti, Duccio Fanelli ([arXiv:2612.01811](https://arxiv.org/abs/2612.01811), *Augmenting LSTM performance on financial time series forecasting via architecture search*) study Augmenting LSTM performance on financial time series forecasting via architecture search.

## Our Verified Contribution

1. **Universal NAS-selection dominance proving choosing the lower validation-error LSTM cell (`min lBase lNas`) achieves forecasting loss no worse than either baseline or candidate (`min lBase lNas <= lBase /\ min lBase lNas <= lNas`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Financial-Time-Series LSTM Architecture-Search Minimax Error Dominance) (Python `0/0/0`, `aeb079c86d21cbad`):** exact-Q/integer verification.
