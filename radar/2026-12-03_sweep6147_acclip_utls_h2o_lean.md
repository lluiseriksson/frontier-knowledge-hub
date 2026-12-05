# Sweep #6147 — Instrument intercomparison of in situ water vapor measurements in the UTLS during the ACCLIP aircraft campaign: Constructive Lean 4 Universal Hygrometer Intercomparison Identity proving two in-situ UTLS water-vapor readings `(m1, m2)` satisfy `min m1 m2 + Int.natAbs ((m1 : Int) - (m2 : Int)) = max m1 m2`, with zero discrepancy iff `m1 = m2`. (`arXiv:2612.04739`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Carly KleinStern, Benjamin Clouser, Adrien Desmoulin, Glenn Diskin, David Sayres, Elisabeth Moyer ([arXiv:2612.04739](https://arxiv.org/abs/2612.04739))
- **Contribution:** `contributions/2026-12-04_acclip-utls-h2o-lean` (#5934)
- **Verification:** Python `0/0/0` (`ec2919fe0cc2db6e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hygrometer Intercomparison Identity proving two in-situ UTLS water-vapor readings `(m1, m2)` satisfy `min m1 m2 + Int.natAbs ((m1 : Int) - (m2 : Int)) = max m1 m2`, with zero discrepancy iff `m1 = m2`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ACCLIP UTLS Water Vapor Intercomparison Spread Identity) (`0/0/0`):** exact arithmetic audit (`ec2919fe0cc2db6e`).
