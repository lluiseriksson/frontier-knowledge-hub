# Sweep #6582 — Digital twins for blood pressure during cardiac surgery: Sky bridge functional autoencoders: Constructive Lean 4 Universal Diastolic-MAP-Systolic Bracket proving whenever diastolic pressure lies strictly below systolic `dbp < sbp`, tripled mean arterial pressure `sbp + 2 * dbp` strictly sits inside `3 * dbp < sbp + 2 * dbp ∧ sbp + 2 * dbp < 3 * sbp` with exact pulse-pressure shift `(sbp + 2 * dbp) - 3 * dbp = sbp - dbp`. (`arXiv:2612.04875`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Angela Zhao, Lee A. Goeddel, Charles H. Brown, Nauder Faraday, Ciprian M. Crainiceanu ([arXiv:2612.04875](https://arxiv.org/abs/2612.04875))
- **Contribution:** `contributions/2026-12-04_cardiac-bp-twin-lean` (#6321)
- **Verification:** Python `0/0/0` (`0431a83902ff53ab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Diastolic-MAP-Systolic Bracket proving whenever diastolic pressure lies strictly below systolic `dbp < sbp`, tripled mean arterial pressure `sbp + 2 * dbp` strictly sits inside `3 * dbp < sbp + 2 * dbp ∧ sbp + 2 * dbp < 3 * sbp` with exact pulse-pressure shift `(sbp + 2 * dbp) - 3 * dbp = sbp - dbp`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Cardiac-Surgery Arterial Mean-Arterial-Pressure Bracket Identity) (`0/0/0`):** exact arithmetic audit (`0431a83902ff53ab`).
