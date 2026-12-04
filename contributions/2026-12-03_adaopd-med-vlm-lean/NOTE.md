# AdaOPD: Mitigating Language-Style Gap in On-Policy Distillation for Medical VLM Post-Training: Constructive Lean 4 Universal on-policy distillation decomposition proving mixed token-level divergence `eVis + eStyle` vanishes IFF both clinical visual-evidence error (`eVis = 0`) and radiology language-style mismatch (`eStyle = 0`) vanish

- **Original Paper:** Cheng Wan, Chenjun Li, Haomiao Chen, Rachit Saluja, Fengbei Liu, Johannes C. Paetzold, [arXiv:2612.02892](https://arxiv.org/abs/2612.02892)
- **Date (UTC):** 2026-12-04T04:51:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f69e1ec3e6462ea8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adaopd_med_vlm.py`](src/verify_adaopd_med_vlm.py), [`lean/AdaopdMedVlm.lean`](lean/AdaopdMedVlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cheng Wan, Chenjun Li, Haomiao Chen, Rachit Saluja, Fengbei Liu, Johannes C. Paetzold ([arXiv:2612.02892](https://arxiv.org/abs/2612.02892), *AdaOPD: Mitigating Language-Style Gap in On-Policy Distillation for Medical VLM Post-Training*) study AdaOPD: Mitigating Language-Style Gap in On-Policy Distillation for Medical VLM Post-Training.

## Our Verified Contribution

1. **Universal on-policy distillation decomposition proving mixed token-level divergence `eVis + eStyle` vanishes IFF both clinical visual-evidence error (`eVis = 0`) and radiology language-style mismatch (`eStyle = 0`) vanish (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdaOPD Medical-VLM Visual-Evidence and Style-Gap Feedback Decomposition) (Python `0/0/0`, `f69e1ec3e6462ea8`):** exact-Q/integer verification.
