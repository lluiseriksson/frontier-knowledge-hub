# Sweep #6707 — Rarefied Aerodynamics of Complex Satellites: A Unified Gas-Kinetic and Monte Carlo Framework: Constructive Lean 4 Universal Hybrid Rarefied-Flow Mesh Partition proving splitting `tot` orbital flow cells into deterministic UGK cells `ugk` and DSMC cells `1 <= mc` (`ugk + mc = tot`) satisfies `ugk < tot` and `tot - ugk = mc`. (`arXiv:2611.41043`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Vignesh Ram Petha Sethuraman, Kexin Wu, Ajith Kumar S ([arXiv:2611.41043](https://arxiv.org/abs/2611.41043))
- **Contribution:** `contributions/2026-12-04_sat-rare-ugk-mc-lean` (#6446)
- **Verification:** Python `0/0/0` (`38e37588ff857b58`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hybrid Rarefied-Flow Mesh Partition proving splitting `tot` orbital flow cells into deterministic UGK cells `ugk` and DSMC cells `1 <= mc` (`ugk + mc = tot`) satisfies `ugk < tot` and `tot - ugk = mc`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hybrid UGK-DSMC Rarefied Satellite-Aerodynamics Domain Partition) (`0/0/0`):** exact arithmetic audit (`38e37588ff857b58`).
