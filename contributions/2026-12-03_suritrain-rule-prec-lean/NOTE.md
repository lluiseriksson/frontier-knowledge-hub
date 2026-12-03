# SuriTrain: A Platform to Train Network Intrusion Detection Rule Engineers: Constructive Lean 4 Universal SOC rule-refinement precision-gain theorem (`Prec = TP / (TP + FP)`)

- **Original Paper:** Koen T. W. Teuwen, Tom Mulders, Emmanuele Zambon, Luca Allodi, [arXiv:2612.03796](https://arxiv.org/abs/2612.03796)
- **Date (UTC):** 2026-12-03T22:40:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a6f79b346294a35e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_suritrain_rule_prec.py`](src/verify_suritrain_rule_prec.py), [`lean/SuritrainRulePrec.lean`](lean/SuritrainRulePrec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Koen T. W. Teuwen, Tom Mulders, Emmanuele Zambon, Luca Allodi ([arXiv:2612.03796](https://arxiv.org/abs/2612.03796), *SuriTrain: A Platform to Train Network Intrusion Detection Rule Engineers*) study SuriTrain: A Platform to Train Network Intrusion Detection Rule Engineers.

## Our Verified Contribution

1. **Universal SOC rule-refinement precision-gain theorem (`Prec = TP / (TP + FP)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`SuriTrain` Suricata Rule Engineering: False-Positive Pruning Precision Gain) (Python `0/0/0`, `a6f79b346294a35e`):** exact-Q/integer verification.
