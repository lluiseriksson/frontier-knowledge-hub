# Sweep #3819 — Reason2Relight: Relighting Gaussian Scenes with VLM Priors: Constructive Lean 4 Universal linear-light transport bound proving summing positive direct (`1 <= lDir`) and ambient (`1 <= lAmb`) relighting components yields total shading strictly exceeding either term (`lDir < lDir + lAmb ∧ lAmb < lDir + lAmb`) (`arXiv:2612.02417`)

- **Date (UTC):** 2026-12-04T09:44:11Z
- **Original author(s):** Jonathan Schmidt, Simon Giebenhain, Matthias Niessner ([arXiv:2612.02417](https://arxiv.org/abs/2612.02417))
- **Contribution:** `contributions/2026-12-04_reason2relight-gs-lean` (#3719)
- **Verification:** Python `0/0/0` (`0a1fb4eb6b12a710`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal linear-light transport bound proving summing positive direct (`1 <= lDir`) and ambient (`1 <= lAmb`) relighting components yields total shading strictly exceeding either term (`lDir < lDir + lAmb ∧ lAmb < lDir + lAmb`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Reason2Relight Gaussian-Scene Direct-Plus-Ambient Radiance Conservation) (`0/0/0`):** exact arithmetic audit (`0a1fb4eb6b12a710`).
