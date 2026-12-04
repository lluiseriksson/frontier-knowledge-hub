# Sweep #4026 — Known by Construction: Calibrating Model-State Instruments Against Models Whose State Was Installed, Hidden, or Never Present: Constructive Lean 4 Universal instrument calibration separation proving strict response ordering across never-present, hidden, and installed control models (`sAbs < sHid` and `sHid < sInst`) decomposes total dynamic range additively (`sInst - sAbs = (sInst - sHid) + (sHid - sAbs)`) (`arXiv:2612.01670`)

- **Date (UTC):** 2026-12-04T09:44:58Z
- **Original author(s):** Manan Wadhwa, Shivam Dubey ([arXiv:2612.01670](https://arxiv.org/abs/2612.01670))
- **Contribution:** `contributions/2026-12-04_state-inst-calib-lean` (#3926)
- **Verification:** Python `0/0/0` (`382e47dcd2c7d863`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal instrument calibration separation proving strict response ordering across never-present, hidden, and installed control models (`sAbs < sHid` and `sHid < sInst`) decomposes total dynamic range additively (`sInst - sAbs = (sInst - sHid) + (sHid - sAbs)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Known-by-Construction Model-State Instrument Calibration Ordering) (`0/0/0`):** exact arithmetic audit (`382e47dcd2c7d863`).
