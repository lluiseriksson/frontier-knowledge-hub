# Sweep #7652 — Post-training weight repair for simulation-based inference: Constructive Lean 4 Universal SBI Mis-Calibration Reduction proving repaired posterior calibration error `1 <= ePost` strictly below unrepaired SBI error `ePre` (`ePost < ePre`) realizes diagnostic gain `ePre - ePost` with `1 <= ePre - ePost`, `ePre - ePost < ePre`, and `(ePre - ePost) + ePost = ePre`. (`arXiv:2611.41264`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Benedikt Maier, Michael Spannowsky ([arXiv:2611.41264](https://arxiv.org/abs/2611.41264))
- **Contribution:** `contributions/2026-12-04_sbi-wt-repair-lean` (#7384)
- **Verification:** Python `0/0/0` (`44f819ad04856bd1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal SBI Mis-Calibration Reduction proving repaired posterior calibration error `1 <= ePost` strictly below unrepaired SBI error `ePre` (`ePost < ePre`) realizes diagnostic gain `ePre - ePost` with `1 <= ePre - ePost`, `ePre - ePost < ePre`, and `(ePre - ePost) + ePost = ePre`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Simulation-Based Inference Post-Training Weight-Repair Coverage-Error Reduction) (`0/0/0`):** exact arithmetic audit (`44f819ad04856bd1`).
