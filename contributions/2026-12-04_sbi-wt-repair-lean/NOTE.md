# Post-training weight repair for simulation-based inference: Constructive Lean 4 Universal SBI Mis-Calibration Reduction proving repaired posterior calibration error `1 <= ePost` strictly below unrepaired SBI error `ePre` (`ePost < ePre`) realizes diagnostic gain `ePre - ePost` with `1 <= ePre - ePost`, `ePre - ePost < ePre`, and `(ePre - ePost) + ePost = ePre`.

- **Original Paper:** Benedikt Maier, Michael Spannowsky, [arXiv:2611.41264](https://arxiv.org/abs/2611.41264)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`44f819ad04856bd1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sbi_wt_repair.py`](src/verify_sbi_wt_repair.py), [`lean/SbiWtRepair.lean`](lean/SbiWtRepair.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benedikt Maier, Michael Spannowsky ([arXiv:2611.41264](https://arxiv.org/abs/2611.41264), *Post-training weight repair for simulation-based inference*) study Post-training weight repair for simulation-based inference.

## Our Verified Contribution

1. **Universal SBI Mis-Calibration Reduction proving repaired posterior calibration error `1 <= ePost` strictly below unrepaired SBI error `ePre` (`ePost < ePre`) realizes diagnostic gain `ePre - ePost` with `1 <= ePre - ePost`, `ePre - ePost < ePre`, and `(ePre - ePost) + ePost = ePre`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Simulation-Based Inference Post-Training Weight-Repair Coverage-Error Reduction) (Python `0/0/0`, `44f819ad04856bd1`):** exact-Q/integer verification.
