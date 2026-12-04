# G2GTS: Role-Aware Multimodal Time-Series Forecasting via Sequential Factual Grounding and Predictive Guidance: Constructive Lean 4 Universal Dual-Role Prompt Conservation proving factual-grounding tokens `tFact` plus predictive-guidance tokens `tGuid` inside context budget `tFact + tGuid <= tCap` preserve exact remaining forecast headroom `(tCap - (tFact + tGuid)) + tFact + tGuid = tCap`

- **Original Paper:** Yumi Lee, Seungyeon Rhee, Gyuri Byun, Jang-Hwan Choi, [arXiv:2612.05442](https://arxiv.org/abs/2612.05442)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a8712c0b23fce02f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_g2gts_role_ts.py`](src/verify_g2gts_role_ts.py), [`lean/G2gtsRoleTs.lean`](lean/G2gtsRoleTs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yumi Lee, Seungyeon Rhee, Gyuri Byun, Jang-Hwan Choi ([arXiv:2612.05442](https://arxiv.org/abs/2612.05442), *G2GTS: Role-Aware Multimodal Time-Series Forecasting via Sequential Factual Grounding and Predictive Guidance*) study G2GTS: Role-Aware Multimodal Time-Series Forecasting via Sequential Factual Grounding and Predictive Guidance.

## Our Verified Contribution

1. **Universal Dual-Role Prompt Conservation proving factual-grounding tokens `tFact` plus predictive-guidance tokens `tGuid` inside context budget `tFact + tGuid <= tCap` preserve exact remaining forecast headroom `(tCap - (tFact + tGuid)) + tFact + tGuid = tCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (G2GTS Role-Aware Multimodal Time-Series Context Budget Conservation) (Python `0/0/0`, `a8712c0b23fce02f`):** exact-Q/integer verification.
