# Sweep #6782 — Reinforcement Learning for Antibiotic Stewardship in a Simulated Hospital Ward with Coupled Within-Host and Transmission Dynamics: Constructive Lean 4 Universal Ward Colonization-Occupancy Balance proving partitioning `tot` hospital beds into colonized/infected `inf` and uninfected `1 <= clean` patients (`inf + clean = tot`) satisfies `inf < tot` and `tot - inf = clean`. (`arXiv:2611.38426`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Hsuan-Wei Lee, Te-Chun Liu ([arXiv:2611.38426](https://arxiv.org/abs/2611.38426))
- **Contribution:** `contributions/2026-12-04_abx-steward-rl-lean` (#6521)
- **Verification:** Python `0/0/0` (`000a1a08ba6ff1fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Ward Colonization-Occupancy Balance proving partitioning `tot` hospital beds into colonized/infected `inf` and uninfected `1 <= clean` patients (`inf + clean = tot`) satisfies `inf < tot` and `tot - inf = clean`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hospital-Ward Antibiotic-Stewardship RL Bed-Occupancy Conservation) (`0/0/0`):** exact arithmetic audit (`000a1a08ba6ff1fd`).
