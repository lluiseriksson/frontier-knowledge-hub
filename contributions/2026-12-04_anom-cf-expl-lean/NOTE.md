# Beyond the Decision Boundary: Explaining Anomaly Detectors through Counterfactuals: Constructive Lean 4 Universal Counterfactual Perturbation Lower Bound proving any valid counterfactual `xCf <= tau` explaining an anomaly `tau < xAnom` must travel at least the boundary margin `xAnom - tau <= xAnom - xCf` with exact overshoot `tau - xCf`

- **Original Paper:** Long Tuan Vo, Minh Tri Doan, Xuan Khoa Hoang Thai, Thu Nguyen, [arXiv:2612.05739](https://arxiv.org/abs/2612.05739)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03ffa7e51aa2d221`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anom_cf_expl.py`](src/verify_anom_cf_expl.py), [`lean/AnomCfExpl.lean`](lean/AnomCfExpl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Long Tuan Vo, Minh Tri Doan, Xuan Khoa Hoang Thai, Thu Nguyen ([arXiv:2612.05739](https://arxiv.org/abs/2612.05739), *Beyond the Decision Boundary: Explaining Anomaly Detectors through Counterfactuals*) study Beyond the Decision Boundary: Explaining Anomaly Detectors through Counterfactuals.

## Our Verified Contribution

1. **Universal Counterfactual Perturbation Lower Bound proving any valid counterfactual `xCf <= tau` explaining an anomaly `tau < xAnom` must travel at least the boundary margin `xAnom - tau <= xAnom - xCf` with exact overshoot `tau - xCf` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Counterfactual Anomaly-Explanation Minimal Boundary-Crossing Distance) (Python `0/0/0`, `03ffa7e51aa2d221`):** exact-Q/integer verification.
