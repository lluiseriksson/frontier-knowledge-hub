# Sensitivity of Clinical Release Decisions to Scarce-Label Recalibration: Constructive Lean 4 Universal recalibration-flip witness proving whenever a clinical model's score clears the old release gate (`tOld <= s`) yet fails the recalibrated gate (`s < tNew`), threshold shift `tNew - tOld` is strictly positive (`1 <= tNew - tOld` and `tNew - tOld = (tNew - s) + (s - tOld)`)

- **Original Paper:** Yaser Kord, Vida Jaberi, Moritz Hess, Jens Timmer, [arXiv:2612.00918](https://arxiv.org/abs/2612.00918)
- **Date (UTC):** 2026-12-04T12:05:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f1d411e001f0a37a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clin_recalib_sens.py`](src/verify_clin_recalib_sens.py), [`lean/ClinRecalibSens.lean`](lean/ClinRecalibSens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaser Kord, Vida Jaberi, Moritz Hess, Jens Timmer ([arXiv:2612.00918](https://arxiv.org/abs/2612.00918), *Sensitivity of Clinical Release Decisions to Scarce-Label Recalibration*) study Sensitivity of Clinical Release Decisions to Scarce-Label Recalibration.

## Our Verified Contribution

1. **Universal recalibration-flip witness proving whenever a clinical model's score clears the old release gate (`tOld <= s`) yet fails the recalibrated gate (`s < tNew`), threshold shift `tNew - tOld` is strictly positive (`1 <= tNew - tOld` and `tNew - tOld = (tNew - s) + (s - tOld)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Scarce-Label Clinical-Release Threshold-Flip Sensitivity Bound) (Python `0/0/0`, `f1d411e001f0a37a`):** exact-Q/integer verification.
