# Sweep #5406 — TurnMaster: A Synthetic Spoken Dialogue Benchmark for Voicebot End-Of-Turn detection: Constructive Lean 4 Universal EOT Latency Slack Conservation proving silence-threshold delay `tPause` plus detector inference `tDec` within SLA `tSla` strictly saves latency when detector speed improves `tDecFast < tDec` (`arXiv:2612.05554`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Camille Lavigne, Youness Dkhissi (LIUM), Valentin Vielzeuf, Antoine Caubri{è}re, Olivier Zhang, Jean-Emile Dartois ([arXiv:2612.05554](https://arxiv.org/abs/2612.05554))
- **Contribution:** `contributions/2026-12-04_turnmaster-eot-lean` (#5242)
- **Verification:** Python `0/0/0` (`bf458904ad1c8664`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal EOT Latency Slack Conservation proving silence-threshold delay `tPause` plus detector inference `tDec` within SLA `tSla` strictly saves latency when detector speed improves `tDecFast < tDec` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (TurnMaster End-of-Turn Voicebot Latency Deadline Bound) (`0/0/0`):** exact arithmetic audit (`bf458904ad1c8664`).
