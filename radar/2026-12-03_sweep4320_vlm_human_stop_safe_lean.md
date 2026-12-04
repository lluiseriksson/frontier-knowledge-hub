# Sweep #4320 — Can VLMs Reason When to Stop for Human Safety?: Constructive Lean 4 Universal human-safety stopping criterion proving whenever reaction plus braking distance stays strictly below human distance (`dRe + dBr < dHum`), residual stopping clearance is strictly positive (`1 <= dHum - (dRe + dBr)`) (`arXiv:2612.00917`)

- **Date (UTC):** 2026-12-04T12:05:33Z
- **Original author(s):** Ryo Hachiuma, Arun George Zachariah, Barnaby Simkin, Jibin Rajan Varghese, Fu-En Yang, Chi-Pin Huang ([arXiv:2612.00917](https://arxiv.org/abs/2612.00917))
- **Contribution:** `contributions/2026-12-04_vlm-human-stop-safe-lean` (#4217)
- **Verification:** Python `0/0/0` (`7290ecaed5d424c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal human-safety stopping criterion proving whenever reaction plus braking distance stays strictly below human distance (`dRe + dBr < dHum`), residual stopping clearance is strictly positive (`1 <= dHum - (dRe + dBr)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VLM Human-Safety Stopping-Distance Clearance Buffer) (`0/0/0`):** exact arithmetic audit (`7290ecaed5d424c7`).
