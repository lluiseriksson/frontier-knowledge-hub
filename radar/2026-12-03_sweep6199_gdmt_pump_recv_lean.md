# Sweep #6199 — Pumping Speed Requirements for GDMT Beam Receivers: Constructive Lean 4 Universal Receiver Pumping Headroom proving installed per-module pumping speed `qLoad < sCap` across `1 <= nMod` cryopump modules strictly exceeds total neutral-beam gas load `nMod * qLoad < nMod * sCap` with exact reserve `nMod * (sCap - qLoad)`. (`arXiv:2612.06083`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** N. S. Sharov, S. V. Polosatkin ([arXiv:2612.06083](https://arxiv.org/abs/2612.06083))
- **Contribution:** `contributions/2026-12-04_gdmt-pump-recv-lean` (#5986)
- **Verification:** Python `0/0/0` (`417ed40496ab5cd6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Receiver Pumping Headroom proving installed per-module pumping speed `qLoad < sCap` across `1 <= nMod` cryopump modules strictly exceeds total neutral-beam gas load `nMod * qLoad < nMod * sCap` with exact reserve `nMod * (sCap - qLoad)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GDMT Neutral-Beam Receiver Vacuum Pumping Capacity Margin) (`0/0/0`):** exact arithmetic audit (`417ed40496ab5cd6`).
