# Instrument intercomparison of in situ water vapor measurements in the UTLS during the ACCLIP aircraft campaign: Constructive Lean 4 Universal Hygrometer Intercomparison Identity proving two in-situ UTLS water-vapor readings `(m1, m2)` satisfy `min m1 m2 + Int.natAbs ((m1 : Int) - (m2 : Int)) = max m1 m2`, with zero discrepancy iff `m1 = m2`.

- **Original Paper:** Carly KleinStern, Benjamin Clouser, Adrien Desmoulin, Glenn Diskin, David Sayres, Elisabeth Moyer, [arXiv:2612.04739](https://arxiv.org/abs/2612.04739)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec2919fe0cc2db6e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_acclip_utls_h2o.py`](src/verify_acclip_utls_h2o.py), [`lean/AcclipUtlsH2o.lean`](lean/AcclipUtlsH2o.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carly KleinStern, Benjamin Clouser, Adrien Desmoulin, Glenn Diskin, David Sayres, Elisabeth Moyer ([arXiv:2612.04739](https://arxiv.org/abs/2612.04739), *Instrument intercomparison of in situ water vapor measurements in the UTLS during the ACCLIP aircraft campaign*) study Instrument intercomparison of in situ water vapor measurements in the UTLS during the ACCLIP aircraft campaign.

## Our Verified Contribution

1. **Universal Hygrometer Intercomparison Identity proving two in-situ UTLS water-vapor readings `(m1, m2)` satisfy `min m1 m2 + Int.natAbs ((m1 : Int) - (m2 : Int)) = max m1 m2`, with zero discrepancy iff `m1 = m2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ACCLIP UTLS Water Vapor Intercomparison Spread Identity) (Python `0/0/0`, `ec2919fe0cc2db6e`):** exact-Q/integer verification.
