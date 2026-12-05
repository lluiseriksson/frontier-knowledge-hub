# Digital twins for blood pressure during cardiac surgery: Sky bridge functional autoencoders: Constructive Lean 4 Universal Diastolic-MAP-Systolic Bracket proving whenever diastolic pressure lies strictly below systolic `dbp < sbp`, tripled mean arterial pressure `sbp + 2 * dbp` strictly sits inside `3 * dbp < sbp + 2 * dbp ∧ sbp + 2 * dbp < 3 * sbp` with exact pulse-pressure shift `(sbp + 2 * dbp) - 3 * dbp = sbp - dbp`.

- **Original Paper:** Angela Zhao, Lee A. Goeddel, Charles H. Brown, Nauder Faraday, Ciprian M. Crainiceanu, [arXiv:2612.04875](https://arxiv.org/abs/2612.04875)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0431a83902ff53ab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cardiac_bp_twin.py`](src/verify_cardiac_bp_twin.py), [`lean/CardiacBpTwin.lean`](lean/CardiacBpTwin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Angela Zhao, Lee A. Goeddel, Charles H. Brown, Nauder Faraday, Ciprian M. Crainiceanu ([arXiv:2612.04875](https://arxiv.org/abs/2612.04875), *Digital twins for blood pressure during cardiac surgery: Sky bridge functional autoencoders*) study Digital twins for blood pressure during cardiac surgery: Sky bridge functional autoencoders.

## Our Verified Contribution

1. **Universal Diastolic-MAP-Systolic Bracket proving whenever diastolic pressure lies strictly below systolic `dbp < sbp`, tripled mean arterial pressure `sbp + 2 * dbp` strictly sits inside `3 * dbp < sbp + 2 * dbp ∧ sbp + 2 * dbp < 3 * sbp` with exact pulse-pressure shift `(sbp + 2 * dbp) - 3 * dbp = sbp - dbp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cardiac-Surgery Arterial Mean-Arterial-Pressure Bracket Identity) (Python `0/0/0`, `0431a83902ff53ab`):** exact-Q/integer verification.
