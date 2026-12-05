# Sweep #6780 — Charge-state determination unifies electrostatic generator behaviour: Constructive Lean 4 Universal Electrostatic Charge Balance proving total induced surface charge `qGen = qLoad + qLeak` with parasitic leakage `1 <= qLeak` strictly bounds delivered load charge `qLoad < qGen` with `qGen - qLoad = qLeak`. (`arXiv:2611.38463`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Hongfa Zhao, Baiqiao Wang, Hanlin Zhou et al. ([arXiv:2611.38463](https://arxiv.org/abs/2611.38463))
- **Contribution:** `contributions/2026-12-04_estat-gen-chg-lean` (#6519)
- **Verification:** Python `0/0/0` (`676a0fbc5e123658`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Electrostatic Charge Balance proving total induced surface charge `qGen = qLoad + qLeak` with parasitic leakage `1 <= qLeak` strictly bounds delivered load charge `qLoad < qGen` with `qGen - qLoad = qLeak`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Electrostatic-Generator Unified Charge-State Conservation Identity) (`0/0/0`):** exact arithmetic audit (`676a0fbc5e123658`).
