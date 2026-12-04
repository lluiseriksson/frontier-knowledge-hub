# Dimensioning of HTS Toroidal Field Coils Winding Pack for High-Field Tokamaks: Methodology and Application to the SF-Plant: Constructive Lean 4 Universal 0D winding-pack sizing bound proving HTS superconductor area `a_hts` inside total winding pack `a_hts + a_cu + a_st + a_cl` satisfies `a_hts < a_wp` whenever structural/stabilizer/coolant area `a_cu + a_st + a_cl >= 1`

- **Original Paper:** L Pittaluga, A Torre, T Auclair, A Stojcheski, B Boudes, Q Le Coz, [arXiv:2612.02481](https://arxiv.org/abs/2612.02481)
- **Date (UTC):** 2026-12-04T04:50:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec6a5ecaa925e295`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hts_tf_coil_wp_area.py`](src/verify_hts_tf_coil_wp_area.py), [`lean/HtsTfCoilWpArea.lean`](lean/HtsTfCoilWpArea.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

L Pittaluga, A Torre, T Auclair, A Stojcheski, B Boudes, Q Le Coz ([arXiv:2612.02481](https://arxiv.org/abs/2612.02481), *Dimensioning of HTS Toroidal Field Coils Winding Pack for High-Field Tokamaks: Methodology and Application to the SF-Plant*) study Dimensioning of HTS Toroidal Field Coils Winding Pack for High-Field Tokamaks: Methodology and Application to the SF-Plant.

## Our Verified Contribution

1. **Universal 0D winding-pack sizing bound proving HTS superconductor area `a_hts` inside total winding pack `a_hts + a_cu + a_st + a_cl` satisfies `a_hts < a_wp` whenever structural/stabilizer/coolant area `a_cu + a_st + a_cl >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Field Tokamak HTS Toroidal-Field Winding-Pack Cross-Section Partition) (Python `0/0/0`, `ec6a5ecaa925e295`):** exact-Q/integer verification.
