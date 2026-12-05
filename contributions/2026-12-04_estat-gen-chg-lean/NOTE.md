# Charge-state determination unifies electrostatic generator behaviour: Constructive Lean 4 Universal Electrostatic Charge Balance proving total induced surface charge `qGen = qLoad + qLeak` with parasitic leakage `1 <= qLeak` strictly bounds delivered load charge `qLoad < qGen` with `qGen - qLoad = qLeak`.

- **Original Paper:** Hongfa Zhao, Baiqiao Wang, Hanlin Zhou et al., [arXiv:2611.38463](https://arxiv.org/abs/2611.38463)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`676a0fbc5e123658`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_estat_gen_chg.py`](src/verify_estat_gen_chg.py), [`lean/EstatGenChg.lean`](lean/EstatGenChg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongfa Zhao, Baiqiao Wang, Hanlin Zhou et al. ([arXiv:2611.38463](https://arxiv.org/abs/2611.38463), *Charge-state determination unifies electrostatic generator behaviour*) study Charge-state determination unifies electrostatic generator behaviour.

## Our Verified Contribution

1. **Universal Electrostatic Charge Balance proving total induced surface charge `qGen = qLoad + qLeak` with parasitic leakage `1 <= qLeak` strictly bounds delivered load charge `qLoad < qGen` with `qGen - qLoad = qLeak`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electrostatic-Generator Unified Charge-State Conservation Identity) (Python `0/0/0`, `676a0fbc5e123658`):** exact-Q/integer verification.
