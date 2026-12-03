# Sweep #538 — Nilpotent Orbits in Maximal Subgroups of Exceptional Groups: Constructive Lean 4 sl_2-Grading Orbit Dimension & Evenness + Zero-Axiom G_2..E_8 & Maximal-Subgroup Cert (`arXiv:2612.02156`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Adam R. Thomas ([arXiv:2612.02156](https://arxiv.org/abs/2612.02156))
- **Contribution:** `contributions/2026-12-03_exceptional-groups-sl2-grading-nilpotent-orbits-and-subgroups-lean` (#522)
- **Verification:** Python `0/0/0` (`2c1b405c92e7fd83`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Universal `sl_2`-Grading Orbit-Dimension & Zero-Axiom `G_2..E_8` Cert (Lean 4 `2/2`, `0 Classical.choice`, `1` axiom-free):** proves `dim O_e = d_1 + 2 sum tail` (even for symplectic `d_1 = 2k`) and certifies all 5 exceptional types + maximal subgroups (`A_2+E_6 < E_8`, etc.) with `[]` axioms.
  - **67-Check Exceptional Nilpotent-Orbit Audit (`0/0/0`):** audits `G_2, F_4, E_6, E_7, E_8`, 14 maximal equal-rank subgroups, and 48 `sl_2`-gradings.
