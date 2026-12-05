# Prediction targets and surrogate models for active learning of spinel oxygen carriers: Constructive Lean 4 Universal Active-Learning Savings proving candidate spinel space `tot` partitioned into explicitly DFT-evaluated compositions `1 <= nDft` and surrogate-screened unqueried candidates `nSur` (`nDft + nSur = tot`) satisfies `nSur < tot` and `tot - nDft = nSur`.

- **Original Paper:** Alfred Juhlin Onbeck, Ivana Stanicic, Radhey Shyam Yadav et al., [arXiv:2611.38088](https://arxiv.org/abs/2611.38088)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0444e50da092fc8d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spinel_al_oxy.py`](src/verify_spinel_al_oxy.py), [`lean/SpinelAlOxy.lean`](lean/SpinelAlOxy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alfred Juhlin Onbeck, Ivana Stanicic, Radhey Shyam Yadav et al. ([arXiv:2611.38088](https://arxiv.org/abs/2611.38088), *Prediction targets and surrogate models for active learning of spinel oxygen carriers*) study Prediction targets and surrogate models for active learning of spinel oxygen carriers.

## Our Verified Contribution

1. **Universal Active-Learning Savings proving candidate spinel space `tot` partitioned into explicitly DFT-evaluated compositions `1 <= nDft` and surrogate-screened unqueried candidates `nSur` (`nDft + nSur = tot`) satisfies `nSur < tot` and `tot - nDft = nSur`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Active-Learning Spinel Oxygen-Carrier DFT-Queried vs Surrogate-Screened Split) (Python `0/0/0`, `0444e50da092fc8d`):** exact-Q/integer verification.
