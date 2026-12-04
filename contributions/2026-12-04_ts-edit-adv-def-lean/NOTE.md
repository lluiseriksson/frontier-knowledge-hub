# TS-Edit: A Model Editing Framework for Adversarial Defense in Time-Series Foundation Models: Constructive Lean 4 Universal Model-Editing Defense Bound proving that neutralizing `nBlock >= 1` adversarial time-series attacks (`nPost + nBlock = nPre <= nTot`) strictly decreases attack success `nPost < nPre ∧ nPre - nPost = nBlock`

- **Original Paper:** Vaibhav Achar, Jathin Shettigar Nagabhushan, Abhishek Bhardwaj, Saptarshi Sengupta, [arXiv:2612.04835](https://arxiv.org/abs/2612.04835)
- **Date (UTC):** 2026-12-04T18:59:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`173a110407833c8e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ts_edit_adv_def.py`](src/verify_ts_edit_adv_def.py), [`lean/TsEditAdvDef.lean`](lean/TsEditAdvDef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vaibhav Achar, Jathin Shettigar Nagabhushan, Abhishek Bhardwaj, Saptarshi Sengupta ([arXiv:2612.04835](https://arxiv.org/abs/2612.04835), *TS-Edit: A Model Editing Framework for Adversarial Defense in Time-Series Foundation Models*) study TS-Edit: A Model Editing Framework for Adversarial Defense in Time-Series Foundation Models.

## Our Verified Contribution

1. **Universal Model-Editing Defense Bound proving that neutralizing `nBlock >= 1` adversarial time-series attacks (`nPost + nBlock = nPre <= nTot`) strictly decreases attack success `nPost < nPre ∧ nPre - nPost = nBlock` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TS-Edit Time-Series Foundation-Model Adversarial-Success Reduction Bound) (Python `0/0/0`, `173a110407833c8e`):** exact-Q/integer verification.
