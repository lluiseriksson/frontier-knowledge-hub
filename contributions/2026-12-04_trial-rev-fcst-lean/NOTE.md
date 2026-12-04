# Can Registry Revision Histories Improve Point-in-Time Forecasts of Clinical Trial Progression?: Constructive Lean 4 Universal Clinical-Funnel Attrition Telescoping proving monotonically ordered trial counts `p3 <= p2 <= p1` satisfy `p3 <= p1` with exact cumulative attrition `(p1 - p2) + (p2 - p3) = p1 - p3`

- **Original Paper:** Joonhyuk Cho, Chaoyi Zhao, Andrew W. Lo, [arXiv:2612.06081](https://arxiv.org/abs/2612.06081)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e974388ca7f8a263`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trial_rev_fcst.py`](src/verify_trial_rev_fcst.py), [`lean/TrialRevFcst.lean`](lean/TrialRevFcst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joonhyuk Cho, Chaoyi Zhao, Andrew W. Lo ([arXiv:2612.06081](https://arxiv.org/abs/2612.06081), *Can Registry Revision Histories Improve Point-in-Time Forecasts of Clinical Trial Progression?*) study Can Registry Revision Histories Improve Point-in-Time Forecasts of Clinical Trial Progression?.

## Our Verified Contribution

1. **Universal Clinical-Funnel Attrition Telescoping proving monotonically ordered trial counts `p3 <= p2 <= p1` satisfy `p3 <= p1` with exact cumulative attrition `(p1 - p2) + (p2 - p3) = p1 - p3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Clinical-Trial Progression Phase-1 to Phase-3 Attrition Conservation) (Python `0/0/0`, `e974388ca7f8a263`):** exact-Q/integer verification.
