# POC flux without sediment traps: estimation from autonomous oxygen concentration measurements: Constructive Lean 4 Universal Redfield oxygen-to-carbon export theorem (`69 * FC = 53 * FO2`)

- **Original Paper:** Radost Waszkiewicz, Jan Turczynowicz, Maciej Lisicki, [arXiv:2612.02275](https://arxiv.org/abs/2612.02275)
- **Date (UTC):** 2026-12-03T22:41:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02dd4aa7045fa2fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ocean_poc_redfield.py`](src/verify_ocean_poc_redfield.py), [`lean/OceanPocRedfield.lean`](lean/OceanPocRedfield.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Radost Waszkiewicz, Jan Turczynowicz, Maciej Lisicki ([arXiv:2612.02275](https://arxiv.org/abs/2612.02275), *POC flux without sediment traps: estimation from autonomous oxygen concentration measurements*) study POC flux without sediment traps: estimation from autonomous oxygen concentration measurements.

## Our Verified Contribution

1. **Universal Redfield oxygen-to-carbon export theorem (`69 * FC = 53 * FO2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autonomous Ocean POC Export Flux: Exact Redfield `106 : 138` Stoichiometry) (Python `0/0/0`, `02dd4aa7045fa2fc`):** exact-Q/integer verification.
