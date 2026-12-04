# Automated Machine Learning for Time-Series Early Warning Systems: Separating Signal from Mirage Alarms: Constructive Lean 4 Universal false-alarm criterion proving under `nTrue + nMirage = nAlarm`, mirage alarms from look-ahead leakage vanish (`nMirage = 0`) IFF every operational alert reflects genuine regime transition signal (`nTrue = nAlarm`)

- **Original Paper:** Frederick von R\"onge, [arXiv:2612.02739](https://arxiv.org/abs/2612.02739)
- **Date (UTC):** 2026-12-04T04:51:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80b2b023d4c6386d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ts_ews_mirage.py`](src/verify_ts_ews_mirage.py), [`lean/TsEwsMirage.lean`](lean/TsEwsMirage.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Frederick von R\"onge ([arXiv:2612.02739](https://arxiv.org/abs/2612.02739), *Automated Machine Learning for Time-Series Early Warning Systems: Separating Signal from Mirage Alarms*) study Automated Machine Learning for Time-Series Early Warning Systems: Separating Signal from Mirage Alarms.

## Our Verified Contribution

1. **Universal false-alarm criterion proving under `nTrue + nMirage = nAlarm`, mirage alarms from look-ahead leakage vanish (`nMirage = 0`) IFF every operational alert reflects genuine regime transition signal (`nTrue = nAlarm`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Series Early-Warning Zero-Mirage-Alarm Equivalence) (Python `0/0/0`, `80b2b023d4c6386d`):** exact-Q/integer verification.
