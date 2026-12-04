# Sweep #2937 — Dimensioning of HTS Toroidal Field Coils Winding Pack for High-Field Tokamaks: Methodology and Application to the SF-Plant: Constructive Lean 4 Universal 0D winding-pack sizing bound proving HTS superconductor area `a_hts` inside total winding pack `a_hts + a_cu + a_st + a_cl` satisfies `a_hts < a_wp` whenever structural/stabilizer/coolant area `a_cu + a_st + a_cl >= 1` (`arXiv:2612.02481`)

- **Date (UTC):** 2026-12-04T04:50:31Z
- **Original author(s):** L Pittaluga, A Torre, T Auclair, A Stojcheski, B Boudes, Q Le Coz ([arXiv:2612.02481](https://arxiv.org/abs/2612.02481))
- **Contribution:** `contributions/2026-12-03_hts-tf-coil-wp-area-lean` (#2846)
- **Verification:** Python `0/0/0` (`ec6a5ecaa925e295`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 0D winding-pack sizing bound proving HTS superconductor area `a_hts` inside total winding pack `a_hts + a_cu + a_st + a_cl` satisfies `a_hts < a_wp` whenever structural/stabilizer/coolant area `a_cu + a_st + a_cl >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (High-Field Tokamak HTS Toroidal-Field Winding-Pack Cross-Section Partition) (`0/0/0`):** exact arithmetic audit (`ec6a5ecaa925e295`).
